import sys
import os.path
import time
import shutil
import subprocess

buildFolder = os.getcwd()
buildEnv = {}

notepad6_config_h = os.path.abspath('../src/config.h')
matepath_config_h = os.path.abspath('../matepath/src/config.h')
projectDir = os.path.abspath('VisualStudio')

# 中文资源已直接烘焙进主程序 rc（由 tools/rebrand.py 生成），
# 不再构建语言 DLL，本脚本只构建主程序并打包。
defaultConfig = {
	'NP2_ENABLE_CUSTOMIZE_TOOLBAR_LABELS': 0,
	'NP2_ENABLE_HIDPI_IMAGE_RESOURCE': 1,

	'NP2_ENABLE_DOT_LOG_FEATURE': 0,

	'NP2_ENABLE_APP_LOCALIZATION_DLL': 0,
	'NP2_ENABLE_TEST_LOCALIZATION_LAYOUT': 0,
	'NP2_ENABLE_LOCALIZE_LEXER_NAME': 0,
	'NP2_ENABLE_LOCALIZE_STYLE_NAME': 0,
}

def update_raw_file(path, content):
	with open(path, 'rb') as fd:
		origin = fd.read()
		if origin == content:
			return
	print('update:', path)
	with open(path, 'wb') as fd:
		fd.write(content)

def update_config_file():
	output = ['#pragma once']
	output.append('')
	for key, value in defaultConfig.items():
		output.append(f'#define {key}\t\t{value}')
	output.append('')
	content = '\n'.join(output).encode('utf-8')
	update_raw_file(notepad6_config_h, content)
	update_raw_file(matepath_config_h, content)


def format_duration(duration):
	second = int(duration)
	duration = round((duration - second)*1000)
	hour, second = divmod(second, 60*60)
	minute, second = divmod(second, 60)
	return f'{hour}:{minute:02d}:{second:02d}.{duration:03d}'

def run_command_in_folder(command, folder):
	print(f'run: {command} @ {folder}')
	os.chdir(folder)
	os.system(command)

def find_7z_path():
	path = shutil.which('7z.exe')
	if path:
		return path

	import winreg
	for program in ['7-Zip', '7-Zip-Zstandard']:
		try:
			key = winreg.OpenKeyEx(winreg.HKEY_LOCAL_MACHINE, rf"SOFTWARE\{program}", access=winreg.KEY_READ)
			path, rtype = winreg.QueryValueEx(key, 'Path')
			winreg.CloseKey(key)
			if rtype == winreg.REG_SZ and os.path.isdir(path):
				path = os.path.join(path, '7z.exe')
				if os.path.isfile(path):
					return path
		except OSError:
			pass
	return '7z.exe'

def zip_folder_inner(folder, output):
	if os.path.exists(output):
		os.remove(output)
	os.chdir(folder)
	program = buildEnv['7z_path']
	with subprocess.Popen([program, 'a', '-tzip', '-mx=9', output], stdout=subprocess.DEVNULL) as proc:
		retcode = proc.poll()
		if retcode:
			print('make zip fail:', retcode, os.path.basename(output))

def get_app_version():
	minor, build, reversion = ['']*3
	path = os.path.join(buildFolder, '../src/VersionRev.h')
	with open(path, encoding='utf-8') as fd:
		for line in fd.read().splitlines():
			items = line.split()
			if len(items) > 2:
				key = items[1]
				value = items[2]
				if key == 'VERSION_MINOR':
					minor = value
				elif key == 'VERSION_BUILD':
					build = value
				elif key == 'VERSION_REV':
					reversion = value
	return f'v{minor}.{build}.{int(reversion):04d}'

def prepare_build_environment():
	app_version = get_app_version()
	buildEnv['app_version'] = app_version
	print('app version:', app_version)

	path = find_7z_path()
	print('7z path:', path)
	buildEnv['7z_path'] = path

	# copy common zip files once
	zipDir = os.path.join(buildFolder, 'temp_zip_dir')
	buildEnv['temp_zip_dir'] = zipDir
	if not os.path.exists(zipDir):
		os.makedirs(zipDir)
	for path in ['../License.txt',
		'../doc/Notepad.ini',
		'../doc/Notepad DarkTheme.ini',
		'../matepath/doc/matepath.ini']:
		target = os.path.join(zipDir, os.path.basename(path))
		if target.endswith('.ini'):
			target = target + '-default'
		if not os.path.exists(target):
			src = os.path.join(buildFolder, path)
			shutil.copyfile(src, target)

def clean_build_temporary():
	zipDir = buildEnv['temp_zip_dir']
	if os.path.exists(zipDir):
		try:
			shutil.rmtree(zipDir)
		except PermissionError:
			pass

def build_main_project(arch):
	command = f'call build.bat Build {arch} Release'
	run_command_in_folder(command, projectDir)

def make_release_artifact():
	app_version = buildEnv['app_version']
	zipDir = buildEnv['temp_zip_dir']
	outDir = os.path.join(buildFolder, 'bin', 'Release')
	# 本仓库产物只保留 HD (High-DPI) 支持的平台，且不含 AVX2/AVX512
	archList = ['ARM64', 'x64']
	for arch in archList:
		folder = os.path.join(outDir, arch)
		notepad6_exe = os.path.join(folder, 'Notepad6.exe')
		matepath_exe = os.path.join(folder, 'matepath.exe')
		if os.path.isfile(notepad6_exe) and os.path.isfile(matepath_exe):
			shutil.copyfile(notepad6_exe, os.path.join(zipDir, 'Notepad6.exe'))
			shutil.copyfile(matepath_exe, os.path.join(zipDir, 'matepath.exe'))
			name = f'Notepad6_zh-Hans_{arch}_{app_version}.zip'
			print('make:', name)
			path = os.path.join(buildFolder, name)
			zip_folder_inner(zipDir, path)
		else:
			print(f'{arch} build failure')

def build_release_artifact():
	update_config_file()
	arch = 'No32bit'
	build_main_project(arch)
	make_release_artifact()

def build_all_release_artifact():
	print('project folder:', projectDir)
	print('build folder:', buildFolder)
	startTime = time.perf_counter()
	prepare_build_environment()
	build_release_artifact()
	clean_build_temporary()
	endTime = time.perf_counter()
	print('total build time:', format_duration(endTime - startTime))

# https://cli.github.com/manual/
# gh auth login
# gh release list -L 2
# gh release upload <tag> <files>
def upload_all_release_artifact(tag):
	files = []
	with os.scandir(buildFolder) as it:
		for entry in it:
			name = entry.name
			if entry.is_file() and name.endswith('.zip'):
				files.append(name)

	print(tag, 'total artifact:', len(files))
	files = ' '.join(files)
	command = f'gh release upload {tag} {files}'
	startTime = time.perf_counter()
	run_command_in_folder(command, buildFolder)
	endTime = time.perf_counter()
	print(tag, 'total upload time:', format_duration(endTime - startTime))

def main(argv):
	if len(argv) < 2:
		print(f"Usage: {os.path.basename(__file__)} [build | list | upload <tag>]")
		return

	action = argv[1]
	if action == 'build':
		build_all_release_artifact()
	elif action == 'list':
		run_command_in_folder('gh release list -L 2', buildFolder)
	elif action == 'upload':
		if len(argv) > 2:
			tag = argv[2]
			upload_all_release_artifact(tag)

if __name__ == '__main__':
	main(sys.argv)
