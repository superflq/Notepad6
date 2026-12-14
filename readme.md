# Notepad6 与 matepath

Notepad6 是一款基于 Scintilla 的轻量级 Windows 文本编辑器，支持语法高亮、代码折叠、自动补全，内置多种编程语言和文档类型的 API 列表。它基于 Florian 的 [Notepad2](https://www.flos-freeware.ch/notepad2.html) 和 XhmikosR 的 [Notepad2-mod](https://xhmikosr.github.io/notepad2-mod/)（以现代 C++ 重写）。matepath 是文件浏览器插件，基于 Florian 的 [metapath](https://www.flos-freeware.ch/archive.html)（以现代 C++ 重写）。

本项目是 [zufuliu/notepad4](https://github.com/zufuliu/notepad4/) 的衍生版本（上游项目），在其基础上做了如下定制：

* 产品更名：Notepad4 → **Notepad6**，可执行文件为 `Notepad6.exe`，配置文件为 `Notepad.ini`
* 构建产物只保留 **HD（高 DPI）+ 简体中文（zh-Hans）** 版本，平台为 x86 / x64 / ARM64
* 简体中文已直接编译进程序本体，无需语言包，任何语言系统下界面均为中文
* 全部文档汉化
* 上游更新时自动同步并重新编译（见 `.github/workflows/sync-upstream.yml`）

[![License](https://img.shields.io/badge/License-BSD%203--Clause-blue.svg)](License.txt) [![Latest release](https://img.shields.io/github/release/superflq/Notepad6.svg)](https://github.com/superflq/Notepad6/releases) [![Downloads](https://img.shields.io/github/downloads/superflq/Notepad6/total.svg)](https://github.com/superflq/Notepad6/releases)

## 二进制程序

最新的开发版构建（每种编译器和平台的 Release 配置产物）可在 [GitHub Actions](https://github.com/superflq/Notepad6/actions) 获取，也可以从源码自行构建，参见 [Wiki](wiki/Build-Notepad6.md)。

| GitHub Actions (MSVC) |
| --------------- |
| [![Build status](https://github.com/superflq/Notepad6/workflows/CI/badge.svg)](https://github.com/superflq/Notepad6/actions) |

## 截图
![主界面（C++ 代码，深色主题）](wiki/screenshots/v24.07HD.png)

更多语言与主题截图见[截图页面](wiki/Screenshots.md)。

## 相比 [Notepad2](https://www.flos-freeware.ch/notepad2.html) 或 [Notepad2-mod](https://xhmikosr.github.io/notepad2-mod/) 的改动：

* 支持书签
* 可标记单词或选区的所有出现位置，并显示匹配计数
* [增强的单词与函数自动补全](wiki/Auto-Completion-in-Notepad6.md)
* [基于上下文的单词自动补全](wiki/Auto-Completion-in-Notepad6.md#基于上下文的自动补全)
* [增强的自动缩进](wiki/Auto-Completion-in-Notepad6.md#自动缩进文本)
* [括号、方括号与引号自动补全](wiki/Auto-Completion-in-Notepad6.md#自动插入文本)
* [通过 CallTip 预览颜色，点击 CallTip 打开颜色对话框](wiki/CallTip.md)
* 支持 Base64 编码与解码
* 语法高亮、代码折叠与 API 列表（见内置[文件扩展名列表](doc/FileExt.txt)）：
	* 纯文本
	* [ABAQUS](tools/lang/ABAQUS.inp)
	* [ActionScript](tools/lang/ActionScript.as)，支持 ActionScript 3 与 4
	* Android Smali，[截图](wiki/Screenshots.md#android-smali)
		* [javap](https://docs.oracle.com/en/java/javase/17/docs/specs/man/javap.html)
		* [Jasmin](https://jasmin.sourceforge.net/)
	* ANSI 字符画
	* [ANSYS](tools/lang/APDL.cdb) 参数化设计语言
	* 汇编语言，[截图](wiki/Screenshots.md#assembler)
		* MASM
		* GNU Assembler
		* [NASM](https://nasm.us/)
	* [Asymptote 矢量图形语言](tools/lang/Asymptote.asy)，支持至 Asymptote 2.70
	* [AutoHotkey_L](tools/lang/AutoHotkey_L.ahk) 与 [AutoHotkey_H](tools/lang/AutoHotkey_H.ahk) 脚本，支持至 v2
	* [AutoIt3](tools/lang/AutoIt3.au3) 脚本，支持至 3.3.16
	* [AviSynth 脚本](tools/lang/AviSynth.avs)，支持至 AviSynth 2.6、AviSynth+ 3.6、GScript 1.1
	* [AWK](tools/lang/Awk.awk)，支持至 GNU AWK 5.3
	* [批处理脚本](tools/lang/Batch.bat)，[截图](wiki/Screenshots.md#batch)
	* [blockdiag](tools/lang/blockdiag.diag)、seqdiag、actdiag 与 nwdiag
	* [C#](tools/lang/CSharp.cs)，支持至 C# 14.0，[截图](wiki/Screenshots.md#c)
		* [Vala](https://wiki.gnome.org/Projects/Vala) 0.54
	* C/C++，[截图](wiki/Screenshots.md#cc)
		* Objective-C/C++，[截图](wiki/Screenshots.md#objective-cc)
		* [C 标准库](tools/lang/C.c)，支持至 C23
		* [C++ STL](tools/lang/CPP.cpp)，支持至 C++23
	* [仓颉 (Cangjie)](tools/lang/Cangjie.cj)，支持至 Cangjie 2025
	* [CSS 样式表](tools/lang/CSS.css)，支持至 2026 年 10 月
		* [SCSS 样式表](tools/lang/SCSS.scss)，支持至 Dart Sass 1.50
		* [Less 样式表](tools/lang/Less.less)，支持至 Less 4.1
		* [HSS 样式表](tools/lang/HSS.hss)
	* [CMake](tools/lang/CMake.cmake)，支持至 CMake 3.29，[截图](wiki/Screenshots.md#cmake)
	* [CoffeeScript](tools/lang/CoffeeScript.coffee)，CoffeeScript 2.7
	* 通用中间语言（CIL）
	* 配置 / 属性文件
		* Apache 配置文件
	* [CSV 文件](https://www.rfc-editor.org/rfc/rfc4180)
	* [D 语言](tools/lang/D.d)，支持至 D 语言 2.0
	* [Dart](tools/lang/Dart.dart)，支持至 Dart 3.11
	* Diff/Patch 文件
	* [Elixir](tools/lang/Elixir.ex)，支持至 Elixir 1.19
	* [Erlang](tools/lang/Erlang.erl)，支持至 Erlang/OTP 28.4
	* [F#](tools/lang/FSharp.fs)，支持至 F# 10.0
	* [Fortran](tools/lang/Fortran.f)，支持至 Fortran 2023
	* [GN Build](tools/lang/GN.gn)，支持至 GN 2019-03-13
	* [Go](tools/lang/Go.go)，支持至 Go 1.26
		* [Go+ (GoPlus)](https://goplus.org/) 与 Q 语言
	* [Gradle](tools/lang/Gradle.gradle)，支持至 Gradle 8.3，[截图](wiki/Screenshots.md#gradle)
	* [GraphViz Dot](tools/lang/GraphViz.dot)，支持至 GraphViz 2.49，[截图](wiki/Screenshots.md#graphviz)
	* [Groovy](tools/lang/Groovy.groovy)，支持至 Groovy 5.0
	* [Haskell](tools/lang/Haskell.hs)，支持至 GHC 9.6
	* [Haxe](tools/lang/Haxe.hx)，支持至 Haxe 4.3
	* [HTML](tools/lang/html.html)，支持至 [WHATWG](https://html.spec.whatwg.org/multipage/) 2026 年 10 月，[截图](wiki/Screenshots.md#html)
		* ASP
		* ASP.NET
		* JSP 与 JSP XML 语法
		* PHP
	* INI 配置文件
	* [Inno Setup](tools/lang/InnoSetup.iss)，支持至 Inno Setup 6.2
	* [Boost Jam](tools/lang/Jamfile.jam)，支持至 Jam 4.4
	* [Java](tools/lang/Java.java)，支持至 Java 25，[截图](wiki/Screenshots.md#java)
		* [BeanShell](https://github.com/beanshell/beanshell)
	* [JavaScript](tools/lang/JavaScript.js)，支持至 ECMAScript 2026，含 [JSX](https://facebook.github.io/jsx/) 与 [Web APIs](https://developer.mozilla.org/en-US/docs/Web/API)
	* [JSON](https://www.json.org) 与 [JSON5](https://json5.org/) 文档
	* [Julia 脚本](tools/lang/Julia.jl)，支持至 Julia 1.9，[截图](wiki/Screenshots.md#julia)
	* [Kotlin](tools/lang/Kotlin.kt)，支持至 Kotlin 2.3
	* [LaTeX](tools/lang/LaTeX.tex)
	* Lisp 脚本（Common Lisp、Clojure、Scheme 等）
	* [LLVM IR](tools/lang/LLVM.ll)，支持至 LLVM 21
		* [MLIR](tools/lang/MLIR.mlir)
	* [Lua 脚本](tools/lang/Lua.lua)，支持至 Lua 5.5
	* Makefile，[截图](wiki/Screenshots.md#makefile)
		* nmake
		* gmake
		* Borland bmake
		* qmake
		* ninja
	* Markdown，支持至 [CommonMark](https://spec.commonmark.org/) 0.31，并包含以下扩展：
		* [GitHub Flavored Markdown](https://github.github.com/gfm/)
		* [GitLab Flavored Markdown](https://docs.gitlab.com/ee/user/markdown.html)
		* [Pandoc's Markdown](https://pandoc.org/MANUAL.html#pandocs-markdown)
	* [Mathematica](tools/lang/Mathematica.nb) 与 [WolframScript](https://www.wolfram.com/wolframscript/)
	* MATLAB，[截图](wiki/Screenshots.md#matlab-octave)
		* Octave
		* Scilab
		* Gnuplot
	* [Nim 脚本](tools/lang/Nim.nim)，支持至 Nim 2.2
	* [NSIS（Nullsoft 可脚本化安装系统）](tools/lang/NSIS.nsi)，支持至 NSIS 3.09
	* [OCaml](tools/lang/OCaml.ml)，支持至 OCaml 5.0
	* Pascal、Delphi
	* [Perl](tools/lang/Perl.pl)，支持至 Perl 5.42，[截图](wiki/Screenshots.md#perl)
	* [PowerBuilder](tools/lang/PowerBuilder.srf)，支持至 PowerBuilder 2025
	* [PowerShell](tools/lang/PowerShell.ps1)，支持至 PowerShell 7.2
	* [Python](tools/lang/Python.py)，支持至 Python 3.15，[截图](wiki/Screenshots.md#python)
	* [PHP 脚本](tools/lang/PHP.php)，支持至 PHP 8.5，[截图](wiki/Screenshots.md#php)
	* Windows 资源脚本
	* [R 语言](tools/lang/R.r)，支持至 R 4.2
	* [REBOL](tools/lang/Rebol.r) 3 与 [Red](tools/lang/Red.red)
	* [Ruby](tools/lang/Ruby.rb)，支持至 Ruby 4.1，[截图](wiki/Screenshots.md#ruby)
	* [Rust](tools/lang/Rust.rs)，支持至 Rust 1.91，[截图](wiki/Screenshots.md#rust)
	* [SAS](tools/lang/SAS.sas)，支持至 SAS Viya 2024.06
	* [Scala](tools/lang/Scala.scala)，支持至 Scala 3.2
	* Shell 脚本
		* [Bash](tools/lang/Bash.sh) 系（sh、bash、dash、ash、zsh、ksh），支持至 Bash 5.3，[截图](wiki/Screenshots.md#shell-script)
		* [C Shell](tools/lang/CShell.csh)（csh、tcsh），支持至 tcsh 6.24
		* [M4 宏](https://www.gnu.org/software/m4/) 与 [Autoconf](https://www.gnu.org/software/autoconf/)
	* SQL 查询
		* [SQL 标准](tools/lang/SQL.sql)，支持至 SQL:2016
		* [MySQL](tools/lang/MySQL.sql)，支持至 MySQL 8.0、MariaDB 10.9
		* [SQLite3](tools/lang/SQLite3.sql)，支持至 3.44
		* [PostgreSQL](tools/lang/PostgreSQL.sql)，PostgreSQL 14
		* [Transact-SQL](tools/lang/Transact-SQL.sql)，SQL Server 2019
		* [Oracle](tools/lang/Oracle.sql)，Oracle 20，不完整
	* [Swift](tools/lang/Swift.swift)，支持至 Swift 6.2
	* TCL，[截图](wiki/Screenshots.md#tcl)
	* [Texinfo](tools/lang/Texinfo.texi)，支持至 Texinfo 7.3
	* [TOML 文件](https://toml.io/)
	* [TypeScript](tools/lang/TypeScript.ts)，支持至 TypeScript 7.0
	* [Typst](tools/lang/Typst.typ)，支持至 Typst 0.14
	* Visual Basic、[VB.NET](tools/lang/VB.NET.vb)、[VB 6.0 与 VBA](tools/lang/VBA.bas)
	* [VBScript](tools/lang/VBScript.vbs)
	* [VHDL](tools/lang/VHDL.vhdl)，支持至 VHDL 2019
	* Verilog HDL，支持至 [Verilog](tools/lang/Verilog.v) 2005 与 [SystemVerilog](tools/lang/SystemVerilog.sv) 2017
	* [Vim 脚本](tools/lang/Vim.vim)
	* [WebAssembly](https://github.com/WebAssembly/wabt/blob/main/src/lexer-keywords.txt)，支持至 wabt 1.0
	* [WinHex 脚本](tools/lang/WinHex.whs) 与模板，支持至 WinHex 20.9
	* [XML 文档](tools/lang/XML.xml)，[截图](wiki/Screenshots.md#xml)
		* [XML Schema](https://www.w3.org/XML/Schema)
		* [XML 样式表](https://www.w3.org/Style/XSL/)
		* SGML 与 DTD
		* Apple 属性列表（Property List）
		* [SVG](https://www.w3.org/TR/SVG2/)
	* [YAML 文档](https://yaml.org/)
	* [Zig](tools/lang/Zig.zig)，支持至 Zig 0.13
	* 其他许多语言
* 按指定层级切换折叠，快捷键：<kbd>Alt</kbd>+<kbd>数字</kbd>
* 无需滚动到块起始行即可折叠当前块，快捷键：<kbd>Alt</kbd>+<kbd>C</kbd>，或右键菜单"切换折叠"
* 改进对中文、日文、韩文的支持：行内输入法（IME）、自动换行、词语选择、大小写转换等
* 插入新的 GUID 与当前时间戳
* 十进制、十六进制、八进制与二进制之间的数字转换
* 在状态栏显示光标位置与选中文本的字符数
* 基于 [Boost 正则表达式库](https://www.boost.org/doc/libs/release/libs/regex/doc/html/boost_regex/syntax/perl_syntax.html)的增强正则支持
* 改进对 NFO ANSI 字符画的支持
* 支持多种 [Windows 系统集成](wiki/System-Integration.md)
* HD 版本支持高 DPI 显示器
* 在 Windows 10 及以上系统支持[深色模式界面](https://github.com/ozone10/win32-darkmodelib)
* 支持使用 Direct2D DirectWrite 渲染，并可在 GDI 与 Direct2D 之间切换
* Direct2D 模式下支持 [FiraCode](https://github.com/tonsky/FiraCode) 等字体的连字（ligature）
* Direct2D 模式下支持彩色字体（Windows 8.1 及以上），可用于显示彩色 [Emoji](https://unicode.org/emoji/charts/full-emoji-list.html) 😊 等
* 实验性支持 RTL 布局（GDI）与双向文本（Direct2D），适用于阿拉伯语和希伯来语
* 支持小数点字体字号
* 支持全屏模式
* 支持 CSS、JavaScript、JSON 与 JSON5 的压缩与格式化
* 支持复制为 RTF
* 支持表达式求值
* 支持文本音译
* 支持 URL 高亮
* 支持从 Visual Studio、Android Studio、IntelliJ IDEA 等拖放文件
* 其他各种大小改动与调整

## 支持的操作系统：
* Windows Vista、7、8、8.1、10 与 11，32 位和 64 位
* Windows Server 2008、2012、2016、2019、2022 与 2025，32 位和 64 位
* ARM64 版 Windows 10 与 11
* 基于 [Wine](https://www.winehq.org/) 的其他系统

## 贡献者：
* [XhmikosR](https://xhmikosr.github.io/notepad2-mod/)
* [Kai Liu](https://code.kliu.org/misc/notepad2/)
* [RL Vision](https://www.rlvision.com/notepad2/about.asp)
* Aleksandar Lekov
* Bruno Barbieri
* Homam
* [GitHub](https://github.com/superflq/Notepad6/graphs/contributors) 上的所有贡献者，以及 Notepad2-mod 的[贡献者列表](https://github.com/XhmikosR/notepad2-mod/graphs/contributors)

## 更多信息：
* [Florian 的 Notepad2 网站](https://www.flos-freeware.ch/notepad2.html)
* [XhmikosR 的 Notepad2-mod 网站](https://xhmikosr.github.io/notepad2-mod/)
* [Scintilla 网站](https://www.scintilla.org/)
* [构建 Notepad6 与 matepath](wiki/Build-Notepad6.md)
* [本地化](wiki/Localization.md)（简体中文已直接编译进程序本体，无需语言包）
* [Notepad6 Wiki](https://github.com/superflq/Notepad6/wiki)
