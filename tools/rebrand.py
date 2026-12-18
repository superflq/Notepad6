#!/usr/bin/env python3
# This file is part of Notepad6.
# See License.txt for details about distribution and modification.
"""Rebrand Notepad4 -> Notepad6 (fork of zufuliu/notepad4).

Applies (idempotently) all fork-specific transformations:
  1. Rename product Notepad4 -> Notepad6, executable -> Notepad6.exe
     (must differ from Windows notepad.exe to avoid IFEO self-recursion),
     config files -> Notepad.ini / "Notepad DarkTheme.ini".
  2. Bake the zh-Hans translations into the main executables, so no
     locale DLLs / locale directory are needed (UI is Chinese everywhere).
  3. Rename files that carry the old name.

This script is run locally and by .github/workflows/sync-upstream.yml
after every upstream merge, so all rules must be idempotent.
"""

import os
import sys

REPO_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))

# fork repository and upstream repository
REPO = 'superflq/Notepad6'
UPSTREAM = 'zufuliu/notepad4'

# ordered replacements (longest / most specific first)
GLOBAL_RULES = [
	# file names referenced from source/build files
	('Notepad4.exe.manifest', 'Notepad.exe.manifest'),
	('Notepad4 DarkTheme.ini-default', 'Notepad DarkTheme.ini-default'),
	('Notepad4.ini-default', 'Notepad.ini-default'),
	('Notepad4 DarkTheme.ini', 'Notepad DarkTheme.ini'),
	('Notepad4.ini', 'Notepad.ini'),
	('Notepad4_min.ico', 'Notepad_min.ico'),
	('Notepad4.ico', 'Notepad.ico'),
	('Notepad4.exe', 'Notepad6.exe'),
	('Notepad4.dll', 'Notepad6.dll'),
	('notepad4.mk', 'notepad6.mk'),
	# window class macro
	('WC_NOTEPAD4', 'WC_NOTEPAD6'),
	# repository URLs (upstream -> fork)
	(f'github.com/{UPSTREAM}', f'github.com/{REPO}'),
	(f'{UPSTREAM}', REPO),
	(f'{UPSTREAM.replace("/", ".")}', REPO.replace("/", ".")),  # winget style id
	# product name, all remaining cases
	('Notepad4', 'Notepad6'),
	('notepad4', 'notepad6'),
	('NOTEPAD4', 'NOTEPAD6'),
	# fork-specific system-integration defaults (owner request, 2026-12-18):
	# context-menu label "使用 Notepad 编辑(&1)", registry key
	# HKCR\*\shell\NotePad, friendly app name "Notepad Text Editor".
	# Placed AFTER the product-name rules so upstream text is already
	# normalized to "Notepad6..." before it is remapped.
	('Edit with Notepad&4', 'Edit with Notepad&1'),
	('Edit with Notepad6', 'Edit with Notepad'),
	('使用 Notepad6 编辑(&4)', '使用 Notepad 编辑(&1)'),
	('*\\\\shell\\\\Notepad6', '*\\\\shell\\\\NotePad'),   # C/C++ escaped literals
	('*\\shell\\Notepad6', '*\\shell\\NotePad'),           # docs / plain comments
	('Notepad6 Text Editor', 'Notepad Text Editor'),
]

# per-file rules applied before the global ones (path relative to repo root)
PATH_RULES = {
	# the "Run" dialog: typing the program name must quick-exit this app,
	# keep both checks on the product name (binary file name is Notepad6.exe)
	'src/Dialogs.cpp': [
		('L"Notepad4") || StrCaseEqual(arg1, L"Notepad4.exe"',
		 'L"Notepad6") || StrCaseEqual(arg1, L"Notepad6.exe"'),
	],
	# matepath default target application is the companion editor binary
	'matepath/src/matepath.cpp': [
		('lstrcpy(szTargetApplication, L"Notepad4.exe");',
		 'lstrcpy(szTargetApplication, L"Notepad6.exe");'),
	],
	# Visual Studio project: explicit TargetName Notepad6
	'build/VisualStudio/Notepad6.vcxproj': [
		('<PropertyGroup>\n    <LinkIncremental',
		 '<PropertyGroup>\n    <TargetName>Notepad6</TargetName>\n    <LinkIncremental'),
	],
	# legacy registry key macro shield is retired: legacy-key cleanup now
	# lives in Dialogs.cpp as split literals, re-injected by inject_legacy_cleanup()
}

# Bake the zh-Hans translations into the main executables (replaces the
# locale DLL mechanism entirely: no locale directory, UI is Chinese on
# every system). The zh-Hans .rc files are full mirrors of the main ones,
# only the include/resource paths differ and the lexer style headers are
# enabled for the DLL builds (kept commented, matching the main .rc).
BAKE_TARGETS = {
	'src/Notepad6.rc': (
		'locale/zh-Hans/Notepad6.rc',
		[
			('#include "../../src/EditLexer.h"', '//#include "EditLexer.h"'),
			('#include "../../src/EditLexers/EditStyle.h"', '//#include "EditLexers/EditStyle.h"'),
			('#include "../../src/', '#include "'),
			# rc 字符串里的转义双反斜杠字面量：..\\..\\res\\ -> ..\\res\\
			('..\\\\..\\\\res\\\\', '..\\\\res\\\\'),
		],
	),
	'matepath/src/matepath.rc': (
		'locale/zh-Hans/matepath.rc',
		[
			('#include "../../matepath/src/', '#include "'),
			('..\\\\..\\\\matepath\\\\res\\\\', '..\\\\res\\\\'),
		],
	),
}

# one-time file renames (idempotent: skipped when target exists)
RENAMES = [
	('src/Notepad4.cpp', 'src/Notepad6.cpp'),
	('src/Notepad4.h', 'src/Notepad6.h'),
	('src/Notepad4.rc', 'src/Notepad6.rc'),
	('src/Notepad4.ver', 'src/Notepad6.ver'),
	('res/Notepad4.ico', 'res/Notepad.ico'),
	('res/Notepad4_min.ico', 'res/Notepad_min.ico'),
	('res/Notepad4.exe.manifest', 'res/Notepad.exe.manifest'),
	('doc/Notepad4.ini', 'doc/Notepad.ini'),
	('doc/Notepad4 DarkTheme.ini', 'doc/Notepad DarkTheme.ini'),
	('build/VisualStudio/Notepad4.sln', 'build/VisualStudio/Notepad6.sln'),
	('build/VisualStudio/Notepad4.vcxproj', 'build/VisualStudio/Notepad6.vcxproj'),
	('build/VisualStudio/Notepad4.vcxproj.filters', 'build/VisualStudio/Notepad6.vcxproj.filters'),
	('build/CodeLite/Notepad4.project', 'build/CodeLite/Notepad6.project'),
	('build/CodeLite/Notepad4.workspace', 'build/CodeLite/Notepad6.workspace'),
	('build/mingw/notepad4.mk', 'build/mingw/notepad6.mk'),
	('Notepad4.cppcheck', 'Notepad6.cppcheck'),
	('locale/zh-Hans/Notepad4.rc', 'locale/zh-Hans/Notepad6.rc'),
	('locale/zh-Hans/Notepad4(zh-Hans).vcxproj', 'locale/zh-Hans/Notepad6(zh-Hans).vcxproj'),
	('locale/zh-Hans/Notepad4(zh-Hans).vcxproj.filters', 'locale/zh-Hans/Notepad6(zh-Hans).vcxproj.filters'),
	('wiki/Auto-Completion-in-Notepad4.md', 'wiki/Auto-Completion-in-Notepad6.md'),
	('wiki/Build-Notepad4.md', 'wiki/Build-Notepad6.md'),
]

# renamed sources whose fork-side target is authoritative: when an upstream
# merge restores the old-name file (modify/delete conflict), drop it instead
# of overwriting the fork version — the baked content comes from the zh-Hans
# mirror below, which upstream keeps in sync with its English .rc
DROP_RESTORED = {
	'src/Notepad4.rc',
}

# directories and files removed by the fork
DELETE_FILES = [
	'appveyor.yml',
	'.gitmodules',
]

# zh-Hans translation mirrors kept in the repository as bake sources.
# Only these two files survive under locale/ (no DLL build projects, no
# other languages); they are never shipped in the release zip.
KEEP_LOCALE_FILES = {
	'locale/zh-Hans/Notepad6.rc',
	'locale/zh-Hans/matepath.rc',
}

TEXT_EXT_SKIP = {
	'.bmp', '.cur', '.ico', '.png', '.jpg', '.jpeg', '.gif', '.webp', '.exe', '.zip', '.7z',
}

# Fork-owned docs contain attribution text that MUST stay verbatim: the
# upstream project URL and the "Notepad4 -> Notepad6" rename statement.
# The global rules below would otherwise rewritem them into self-references
# ("upstream superflq/Notepad6", "Notepad6 -> Notepad6"). Shield these exact
# fragments before applying the rules and restore them afterwards.
DOC_EXEMPT = {
	'readme.md',
	'wiki/Localization.md',
}
PROTECTED_FRAGMENTS = (
	'zufuliu/notepad4',            # upstream repo URL (also inside https://...)
	'Notepad4 → **Notepad6**',     # product rename explanation
)

# Legacy context-menu key cleanup, re-injected into src/Dialogs.cpp after
# every upstream merge (upstream overwrites this file via --theirs; without
# the injection the cleanup would vanish). The digits stay split across two
# literals so the global rename rules can never see "Notepad4"/"Notepad6"
# byte sequences inside this block.
LEGACY_MENU_ANCHORS = (
	# post-rules form (global rules map upstream's Notepad4.exe -> NotePad.exe)
	'\t// delete the old one: HKEY_CLASSES_ROOT\\*\\shell\\NotePad.exe\n',
	# raw upstream form, in case rules ever change
	'\t// delete the old one: HKEY_CLASSES_ROOT\\*\\shell\\Notepad4.exe\n',
)
LEGACY_MENU_BLOCK = (
	'\t// delete legacy registry keys left by Notepad2/3/4/6-era tools so the\n'
	'\t// current "NotePad" menu is the only one. (Re-injected by rebrand.py\n'
	'\t// after every upstream merge; digits stay split to survive renames.)\n'
	'\tRegDeleteTree(HKEY_CLASSES_ROOT, L"*\\\\shell\\\\Notepad" L"2");\n'
	'\tRegDeleteTree(HKEY_CLASSES_ROOT, L"*\\\\shell\\\\Notepad" L"2.exe");\n'
	'\tRegDeleteTree(HKEY_CLASSES_ROOT, L"*\\\\shell\\\\Notepad" L"3");\n'
	'\tRegDeleteTree(HKEY_CLASSES_ROOT, L"*\\\\shell\\\\Notepad" L"3.exe");\n'
	'\tRegDeleteTree(HKEY_CLASSES_ROOT, L"*\\\\shell\\\\Notepad" L"4");\n'
	'\tRegDeleteTree(HKEY_CLASSES_ROOT, L"*\\\\shell\\\\Notepad" L"4.exe");\n'
	'\tRegDeleteTree(HKEY_CLASSES_ROOT, L"*\\\\shell\\\\Notepad" L"6");\n'
	'\tRegDeleteTree(HKEY_CLASSES_ROOT, L"*\\\\shell\\\\Notepad" L"6.exe");\n'
)


def read_text(path):
	with open(path, 'rb') as fd:
		data = fd.read()
	if data.startswith(b'\xff\xfe') or data.startswith(b'\xfe\xff'):
		return data.decode('utf-16'), 'utf-16'
	if data.startswith(b'\xef\xbb\xbf'):
		return data.decode('utf-8-sig'), 'utf-8-sig'
	try:
		return data.decode('utf-8'), 'utf-8'
	except UnicodeDecodeError:
		return None, None


def write_text(path, text, encoding):
	with open(path, 'w', encoding=encoding, newline='') as fd:
		fd.write(text)


def apply_rules(text, rules):
	for old, new in rules:
		text = text.replace(old, new)
	return text


def rewrite_file(path):
	rel = os.path.relpath(path, REPO_DIR).replace('\\', '/')
	text, encoding = read_text(path)
	if text is None:
		# unknown encoding (e.g. GBK): fall back to byte-level replacement,
		# all rules are pure ASCII so this is safe for ASCII-superset encodings
		with open(path, 'rb') as fd:
			data = fd.read()
		for old, new in GLOBAL_RULES:
			data = data.replace(old.encode('ascii'), new.encode('ascii'))
		with open(path, 'wb') as fd:
			fd.write(data)
		return True

	rules = list(PATH_RULES.get(rel, [])) + GLOBAL_RULES
	if rel == 'tools/rebrand.py' or rel == '.github/workflows/sync-upstream.yml':
		# sync workflow must keep pointing at the upstream repository
		return False
	# normalize line endings so rules can use plain '\n'
	had_crlf = '\r\n' in text
	if had_crlf:
		text = text.replace('\r\n', '\n')

	# shield attribution fragments in fork-owned docs so the global rename
	# rules don't corrupt the upstream reference or the rename statement.
	# compare against the pre-shield text so protection alone never counts
	# as a rewrite (keeps the run idempotent).
	original = text
	restore = {}
	if rel in DOC_EXEMPT:
		for i, frag in enumerate(PROTECTED_FRAGMENTS):
			token = f'\x00NP6PROTECT{i}\x00'
			if frag in text:
				text = text.replace(frag, token)
				restore[token] = frag

	updated = apply_rules(text, rules)
	for token, frag in restore.items():
		updated = updated.replace(token, frag)
	if updated != original:
		if had_crlf:
			updated = updated.replace('\n', '\r\n')
		write_text(path, updated, encoding)
		return True
	return False


def bake_chinese_resources():
	"""Overwrite the main .rc files with the zh-Hans mirrors (path-fixed).

	If the mirror is missing (an upstream merge consumed it via git rename
	detection and left the content in the target .rc), apply the bake rules
	to the target itself — all bake rules are idempotent.
	"""
	for target, (source, rules) in BAKE_TARGETS.items():
		src_path = os.path.join(REPO_DIR, *source.split('/'))
		dst_path = os.path.join(REPO_DIR, *target.split('/'))
		if os.path.exists(src_path):
			path = src_path
		elif os.path.exists(dst_path):
			path = dst_path
		else:
			continue
		text, encoding = read_text(path)
		if text is None:
			print('bake skipped (unknown encoding):', source)
			continue
		had_crlf = '\r\n' in text
		if had_crlf:
			text = text.replace('\r\n', '\n')
		text = apply_rules(text, rules)
		if had_crlf:
			text = text.replace('\n', '\r\n')
		write_text(dst_path, text, encoding)
		print('bake:', os.path.relpath(path, REPO_DIR).replace('\\', '/'),
		      '->', target)


def inject_legacy_cleanup():
	"""Re-pin the legacy context-menu key cleanup into src/Dialogs.cpp.

	Upstream merges overwrite this file, dropping the block; an anchor
	comment line always survives because it is part of upstream's own text.
	"""
	path = os.path.join(REPO_DIR, 'src', 'Dialogs.cpp')
	text, encoding = read_text(path)
	if text is None:
		print('legacy cleanup skipped (unknown encoding): Dialogs.cpp')
		return
	normalized = text.replace('\r\n', '\n')
	if 'RegDeleteTree(HKEY_CLASSES_ROOT, L"*\\\\shell\\\\Notepad" L"2");' in normalized:
		return  # already present
	anchor = next((a for a in LEGACY_MENU_ANCHORS if a in normalized), None)
	if anchor is None:
		print('legacy cleanup skipped (anchor missing): Dialogs.cpp')
		return
	normalized = normalized.replace(anchor, LEGACY_MENU_BLOCK + anchor, 1)
	if '\r\n' in text:
		normalized = normalized.replace('\n', '\r\n')
	write_text(path, normalized, encoding)
	print('inject: legacy menu-key cleanup -> src/Dialogs.cpp')


def main():
	# file renames first, so per-path rules always see the new names
	for old, new in RENAMES:
		src = os.path.join(REPO_DIR, *old.split('/'))
		dst = os.path.join(REPO_DIR, *new.split('/'))
		if os.path.exists(src):
			if os.path.exists(dst):
				if old in DROP_RESTORED:
					# upstream merge restored the old-name file; the fork's
					# baked target (zh-Hans content) is authoritative
					os.remove(src)
					print('drop restored upstream copy:', old, '(fork keeps', new + ')')
				else:
					# both exist after a merge: upstream content wins, the
					# walk below re-applies all rename rules to it
					os.replace(src, dst)
					print('rename (overwrite):', old, '->', new)
			else:
				os.replace(src, dst)
				print('rename:', old, '->', new)

	changed = 0
	for root, dirs, files in os.walk(REPO_DIR):
		dirs[:] = [d for d in dirs if d not in ('.git', '.workbuddy', '__pycache__', 'scintilla', 'bin', 'obj', 'temp_zip_dir')]
		for name in files:
			ext = os.path.splitext(name)[1].lower()
			if ext in TEXT_EXT_SKIP:
				continue
			path = os.path.join(root, name)
			rel = os.path.relpath(path, REPO_DIR).replace('\\', '/')
			if rel == os.path.relpath(__file__, REPO_DIR).replace('\\', '/'):
				continue
			if rewrite_file(path):
				changed += 1
				print('rewrite:', rel)

	# bake the zh-Hans translations into the main .rc files
	# (runs after the walk so the sources are already rebranded)
	bake_chinese_resources()

	# re-pin the fork's legacy-key cleanup into the (possibly overwritten)
	# Dialogs.cpp so every upstream merge keeps the cleanup alive
	inject_legacy_cleanup()

	# keep only the zh-Hans mirror .rc files under locale/ (bake sources);
	# drop the DLL build mechanism and every other language
	locale_dir = os.path.join(REPO_DIR, 'locale')
	if os.path.isdir(locale_dir):
		for root, dirs, files in os.walk(locale_dir, topdown=False):
			for name in files:
				path = os.path.join(root, name)
				rel = os.path.relpath(path, REPO_DIR).replace('\\', '/')
				if rel not in KEEP_LOCALE_FILES:
					os.remove(path)
					print('delete:', rel)
			for name in dirs:
				path = os.path.join(root, name)
				if not os.listdir(path):
					os.rmdir(path)

	# files removed by the fork
	for name in DELETE_FILES:
		path = os.path.join(REPO_DIR, *name.split('/'))
		if os.path.exists(path):
			os.remove(path)
			print('delete:', name)

	# wiki submodule bookkeeping: the fork owns the wiki content.
	# Upstream may turn wiki/ into a git submodule (r6496); git then leaves a
	# wiki~upstream_main gitlink that git add -A cannot index. Remove it.
	wiki_git = os.path.join(REPO_DIR, 'wiki', '.git')
	if os.path.exists(wiki_git):
		import shutil
		shutil.rmtree(wiki_git)
		print('delete: wiki/.git/')
	for name in os.listdir(REPO_DIR):
		if name.startswith('wiki~'):
			path = os.path.join(REPO_DIR, name)
			if os.path.isdir(path):
				import shutil
				shutil.rmtree(path)
			else:
				os.remove(path)
			print('delete:', name)

	print(f'rebrand done, {changed} file(s) rewritten.')


if __name__ == '__main__':
	main()
