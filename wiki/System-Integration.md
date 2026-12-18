⚠警告：修改系统集成需要管理员权限。以管理员身份运行 Notepad6.exe 或 matepath.exe 后：

对于 Notepad6，点击菜单"设置" -> "高级设置" -> "系统集成..."。

对于 matepath，点击右键菜单"选项..."，然后点击"位置"（最后一个选项卡）。

![System Integration](screenshots/SystemIntegration.png)

以下系统集成基于 Florian 的文章 [Notepad2 ― Replacing Windows Notepad](https://www.flos-freeware.ch/doc/notepad2-Replacement.html)。将 Notepad6 配置为其他应用外部工具的方法见[命令行开关](https://github.com/superflq/Notepad6/wiki/Command-Line-Switches)。

## 将 Notepad6 或 matepath 添加到 Windows 资源管理器右键菜单
对于 Notepad6，勾选后添加以下注册表项：
```text
HKEY_CLASSES_ROOT\*\shell\NotePad
    (Default)               REG_SZ      Edit with Notepad
    icon                    REG_SZ      Notepad6.exe
    command
        (Default)           REG_SZ      "Notepad6.exe" "%1"
```

对于 matepath，勾选后添加以下注册表项：
```text
HKEY_CLASSES_ROOT\Folder\shell\matepath
    (Default)               REG_SZ      Open in matepath
    icon                    REG_SZ      matepath.exe
    command
        (Default)           REG_SZ      "matepath.exe" "%1"
```

其中 `Edit with Notepad` 或 `Open in matepath` 是系统集成对话框的"右键菜单文字"输入框内容；Notepad6.exe 或 matepath.exe 是 Notepad6.exe 或 matepath.exe 的完整路径。

💡注意：在 Windows XP 上，取消勾选该选项时程序可能无法移除此集成，此时请手动运行 regedit.exe，删除 `HKEY_CLASSES_ROOT\*\shell\NotePad` 或 `HKEY_CLASSES_ROOT\Folder\shell\matepath`。

## 启用任务栏跳转列表
对于 Notepad6，勾选后添加以下注册表项：
```text
HKEY_CLASSES_ROOT\Applications\Notepad6.exe
    AppUserModelID          REG_SZ      NotePad Text Editor
    FriendlyAppName         REG_SZ      NotePad Text Editor
    shell\open\command
        (Default)           REG_SZ      "Notepad6.exe" "%1"
```

对于 matepath，勾选后添加以下注册表项：
```text
HKEY_CLASSES_ROOT\Applications\matepath.exe
    AppUserModelID          REG_SZ      matepath File Browser
    FriendlyAppName         REG_SZ      matepath File Browser
    shell\open\command
        (Default)           REG_SZ      "matepath.exe" "%1"
```

其中 `AppUserModelID` 是 `ShellAppUserModelID` 首选项（位于 `Settings2` 段），用法见 https://docs.microsoft.com/en-us/windows/win32/shell/appids 。`FriendlyAppName` 是系统集成对话框的"应用程序名称"输入框内容。

💡注意 1：对于 Notepad6，启用跳转列表会启用使用系统 MRU（`Settings2` 段的 `ShellUseSystemMRU` 首选项，默认启用）。

💡注意 2：matepath 的任务栏跳转列表目前不生效，但该选项可用于更改 matepath 任务栏图标显示的应用名称。

💡注意 3：在 Windows XP 上，取消勾选该选项时程序可能无法移除此集成，此时请手动运行 regedit.exe，删除 `HKEY_CLASSES_ROOT\Applications\Notepad6.exe` 或 `HKEY_CLASSES_ROOT\Applications\matepath.exe`。

## 通过注册表替换 Windows 记事本
仅 Notepad6 支持，勾选后添加以下注册表项：
```text
HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Image File Execution Options\notepad.exe
    (Default)                               REG_SZ      Notepad6.exe
    Debugger                                REG_SZ      "Notepad6.exe" /z
    UseFilter                               REG_DWORD   0
```
