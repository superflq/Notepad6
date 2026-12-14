## 关于本仓库的界面语言

**Notepad6（本仓库）已将简体中文资源直接编译进程序本体**，不再需要 `locale\zh-Hans` 语言 DLL，也不随安装包附带语言目录。在任何语言的 Windows 系统上运行，界面都是简体中文。

实现方式：构建前由 `tools/rebrand.py` 把 `locale/zh-Hans/` 下的中文翻译资源 rc（源自上游）烘焙进 `src/Notepad6.rc` 与 `matepath/src/matepath.rc`，同时把 config.h 的 `NP2_ENABLE_APP_LOCALIZATION_DLL` 设为 0。上游更新翻译后，同步工作流会自动重新烘焙，无需人工干预。

## 如果你想改用其他语言

本仓库只维护简体中文版。若你需要其他语言或英文界面，建议：

* 直接使用上游 [zufuliu/notepad4](https://github.com/zufuliu/notepad4/)：它支持卫星语言 DLL（含多语言下载包），按系统语言自动切换。
* 或自行构建：参考上游 wiki 的本地化文档，把 `config.h` 中的 `NP2_ENABLE_APP_LOCALIZATION_DLL` 设为 1 并按上游流程构建语言 DLL。

## 给翻译贡献者

中文翻译文件在上游仓库维护（`locale/zh-Hans/` 目录），上游合并后本仓库自动继承。如需修正中文翻译，请到上游仓库提 issue / pull request，本仓库会在下一次同步时自动获得更新。
