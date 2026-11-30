> 先配好科学上网，如果没有这个条件，很多环境/软件的安装部署都做不了【虽然后续软件，除了claude-code，我都已经共享，但还是建议先搞好科学上网】
>
> 以下基础环境，建议手动操作一遍，至少知道Agent工具底层依赖的这边环境有哪些，实在搞不定就先安装codex、claude code、codebuddy，然后用这些智能体帮助安装
>

# windows
## git
### 下载安装
下载地址：

[Git - Install for Windows](https://git-scm.com/install/windows)



下载安装合适的系统版本，下载获得安装包install【可能需要翻墙，我已下载好，详见后续分享资源库】

<!-- 这是一张图片，ocr 内容为：GIT EVERYTHING-IS-LOCAL TYPE/TO SEARCH ENTIRE SITE... INSTALL LATEST VERSION:2.56.1(RELEASE NOTES) ABOUT LEARN BUILD FROM SOURCE TOOLS LINUX WINDOWS MACOS REFERENCE CLICK HERE TO DOWNLOAD THE LATEST(2.56.1) X64 VERSION OF GIT FOR WINDOWS. THIS IS THE MOST INSTALL RECENT MAINTAINED BUILD. IT WAS RELEASED 17 DAYS AGO,ON 2026-11-10. COMMUNITY OTHER GIT FOR WINDOWS DOWNLOADS STANDALONE INSTALLER GIT FOR WINDOWS/X64 SETUP. THE ENTIRE PRO GIT BOOK GIT FOR WINDOWS/ARM64 SETUP. WRITTEN BY SCOTT CHACON AND BEN STRAUB IS AVAILABLE TO PORTABLE("THUMBDRIVE EDITION') READ ONLINE FOR FREE .DEAD GIT FOR WINDOWS/X64 PORTABLE. TREE VERSIONS ARE AVAILABLE ON AMAZON.COM GIT FOR WINDOWS/ARM64 PORTABLE. USING WINGET TOOL INSTALL WINGET TOOL IF YOU DON'T ALREADY HAVE IT, THEN TYPE THIS COMMAND IN COMMAND PROMPT OR POWERSHELL. WINGET INSTALL --ID GIT.GIT -E --SOURCE WINGET NOTE:THE GIT.GIT PACKAGE IN WINGETIS NOTMAINTAINTAINED BY THE GIT FROIECT AND MIGHT DEVIATE FROM THE LATEST OFFICIAL VERSION. -->
![](https://cdn.nlark.com/yuque/0/2026/png/26153489/1795743453575-9f6d2621-bab3-4097-b0b6-89ba8b77e0d2.png)



双击安装包运行：

<!-- 这是一张图片，ocr 内容为：EXE GIT-2.56.1-64- BIT.EXE -->
![](https://cdn.nlark.com/yuque/0/2026/png/26153489/1795743678602-c7dcd1aa-acdd-4e9c-ab36-819da5ad8165.png)



重新打开一个 **PowerShell / CMD** 或在桌面右键选择 **Open Git Bash here**，执行：git --version

若正常输出版本号（例如 `git version 2.x.x.windows.1`），说明安装成功。

<!-- 这是一张图片，ocr 内容为：S C:\WINDOWS\SYSTEM32\WINDOWSPOWERSHELL\V1.0> GIT --VERSION PS C:AWI GIT VERSION 2.39.1.WINDOWS.1 PS C:\WINDOWS\SYSTEM32\WINDOWSPOWERSHEL1\V1.0> -->
![](https://cdn.nlark.com/yuque/0/2026/png/26153489/1795743765968-0cd06887-05d7-480b-bb07-0f0f00fa6d6b.png)



### 基本配置
+ 配置用户名与邮箱（提交记录标识）

在 Git Bash 或 PowerShell 中运行：

```plain
git config --global user.name "你的名字"
git config --global user.email "你的邮箱@example.com"
```

查看是否生效：

```plain
git config --list
```

<!-- 这是一张图片，ocr 内容为：PS C:\WINDOWS\SYSTEM32\WINDOWSPOWERSHEL1\V1.0> 1.0> GIT CONFIG --LIST DIFF.ASTEXTPLAIN.TEXTCONV-ASTEXTPLAIN FILTER.LFS.CLEAN GIT-LFS CLEAN -- %F FILTER.LFS.SMUDGE GIT-LFS SMUDGE -- %F FILTER.LFS.PROCESS-GIT-LFS FILTER-PROCESS FILTER HTTP -/ACKAND-OPENSST HT CORE.AUTOCRLITRUE CORE.FSCACHE-TRUE CORE.SYMLINKS-FALSE PULL.REBASEFALSE CREDENTIAL.HELPER-MANAGER CREDENTIAL.HTTPS://DEV.AZURE.COM USEHTTPPATH-TRUE INIT.DEFAULTBRANCHMASTER CREDENTIAL.HTTP://101.37.28.133:9091.PROVIDER-GITLAB L.HTTPS://GITEE.COM PROVIDER-GENERIC USER.NAME-: USER.EMAI1-: 010 MERGE.TOOL-K DIFF DIFF.GUITOOLKDIFF3 CORE.EDITOR-"C://PROGRAM FILES (X86)/GITEXTENSIONS/GITEXTENSIONS.EXE" FILEEDITOR MERGETOOL.KDIFF3.PATH-C:/PROGRAM FILES/KDIFF3/KDIFF3.EXE M FILES/KDIFF3/KDIFF3.EXE DIFFTOOL.KDIFF3.PATH-C:/PROGRAM F SAFE.DIRECTORY-D:/ZHUPENG/IDEA/JAVA-CODE TO DINOSTONSN.LNHMENALIDEALEN -->
![](https://cdn.nlark.com/yuque/0/2026/png/26153489/1795743895082-e9398f0e-e2c4-450f-af66-c3438953968c.png)

## Node.js
在 Windows 上安装 Node.js（同时会附带安装 npm 包管理器），最推荐 官方 LTS 安装包（适合单版本/省心上手）或 nvm-windows 多版本管理工具（适合需要频繁切换 Node 版本的开发场景）。



下载地址：

[Node.js — 下载 Node.js®](https://nodejs.org/zh-cn/download)

<!-- 这是一张图片，ocr 内容为：下载NODE.JSR 和 日 获得适用于 的NODE.JSR 且使用 WINDOWS LTS FNM V26.13.1 NPM 提示 WANT NEW FEATURES SOONER? GET THE LATEST NODEIS VERSION INSTEAD AND TRY THELATESTIMPROVEMENTS! #下载并安装FNM: WINGET INSTALL SCHNIZ.FNM 方式一 #下载并安装NODE.JS: FNM INSTALL 26 #验证NODE.JS 版本: 8  NODE -V # SHOULD PRINT "V26.1", 6 #验证NPM版本: 0 NPM -V # SHOULD PRINT "11.20.0". POWERSHELL "FNM"是一个跨平台的NODE.JS版本管理器.如果遇到任何问题,请访问FNM的网站A 或者获得适用于 平台的NODE.JSR构建. X64 WINDOWS 方式二 独立文件(.ZIP) WINDOWS安装程序(.MSI) 阅读此版本的变更日志7或博客文章. 了解有关NODEJS发布的更多信息,包括发布时间表和长期支持版本的状态. 了解如何验证7已签名的SHASUMS. 正在寻找NODE.JS的源代码?下载已签名的NODE.JS源代码压缩包入. 检查NIGHTY 入二进制文件或所有之前的版本或用于其他平台的非官方的7二进制文件. -->
![](https://cdn.nlark.com/yuque/0/2026/png/26153489/1795744255917-84dcce35-46de-47f0-9640-d710648cbb93.png)



方式二下载的文件见分享资源库，一路安装继续下一步即可

<!-- 这是一张图片，ocr 内容为：ARCHIVE NODE-V26.13.1- X64.MSI 36.6 MB -->
![](https://cdn.nlark.com/yuque/0/2026/png/26153489/1795744319184-7254731d-ef3b-471b-8ef6-40b55dee221a.png)



验证是否安装成功：

<!-- 这是一张图片，ocr 内容为：PS C:\WINDOWS\SYSTEM32\WINDOWSPOWERSHELL\V1.0> A- NODE V16.13.1 PS C:\WINDOWS\SYSTEM32\WINDOWSPOWERSHEL1\V1.0> NPMA-Y 8.1.2 -->
![](https://cdn.nlark.com/yuque/0/2026/png/26153489/1795744396128-bdeb1d1e-795d-4f0c-8506-7e2a8b891e07.png)

## python
在 Windows 上安装 **Python**，最推荐 **Python 官网安装包**（单版本、最省心）或 `**uv**`** / **`**pyenv-win**`（多版本或现代 Python 工程管理）。安装时最关键的一步是勾选 **Add python.exe to PATH**。

下载地址：

[Python Releases for Windows](https://www.python.org/downloads/windows/)

<!-- 这是一张图片，ocr 内容为：PYTHON >> DOWNLOADS 2>>WINDOWS PYTHON RELEASES FOR WINDOWS - LATEST PYTHON INSTALL MANAGER - PYTHON INSTALL MANAGER 26.4 LATEST PYTHON 3 RELEASE - PYTHON 3.15.2 PRE-RELEASES STABLE RELEASES PYTHON INSTALL MANAGER 26.5 BETA 1 - NOV. 18,2026 PYTHON 3.14.10 - OCT.25,2026 DOWNLOAD USING THE PYTHON INSTALL MANAGER. DOWNLOAD INSTALLER (MSIX) DOWNLOAD MSL PACKAGE DOWNLOAD WINDOWS INSTALLER (64-BIT) " PYTHON 3.16.0A2-NOV.10,2026 DOWNLOAD WINDOWS INSTALLER (32-BIT) DOWNLOAD WINDOWS RELEASE MANIFEST " DOWNLOAD WINDOWS INSTALLER (ARM64) PYTHON 3.16.0AL - OCT.13,2026 - DOWNLOAD WINDOWS EMBEDDABLE PACKAGE (64-BIT) DOWNLOAD WINDOWS RELEASE MANIFEST - DOWNLOAD WINDOWS EMBEDDABLE PACKAGE (32-BIT) PYTHON 3.15.0RC3 - OCT.2,2026 - DOWNLOAD WINDOWS EMBEDDABLE PACKAGE (ARM64) - DOWNLOAD WINDOWS INSTALLER (64-BIT) DOWNLOAD WINDOWS RELEASE MANIFEST DOWNLOAD WINDOWS INSTALLER(32-BIT) PYTHON3.15.2 - 0CT.25,2026 DOWNLOAD WINDOWS INSTALLER (ARM64) DOWNLOAD USING THE PYTHON INSTALL MANAGER.  DOWNLOAD WINDOWS EMBEDDABLE PACKAGE (64-BIT) - DOWNLOAD WINDOWS EMBEDDABLE PACKAGE (32-BIT) * DOWNLOAD WINDOWS INSTALLER (64-BIT) - DOWNLOAD WINDOWS EMBEDDABLE PACKAGE (ARM64) ` DOWNLOAD WINDOWS INSTALLER(32-BIT) ` DOWNLOAD WINDOWS RELEASE MANIFEST , DOWNLOAD WINDOWS INSTALLER (ARM64) PVTHON INSTALLMANAGER 264 BETA3-SENT 15 2026 DOUNLAAD WAINDAME. -->
![](https://cdn.nlark.com/yuque/0/2026/png/26153489/1795744606614-003a8cda-da1a-404a-943e-52a8666acc3b.png)



同样有人无法下载，软件我已下载（win+mac），见分享资源库

<!-- 这是一张图片，ocr 内容为：10 36.6 MB EXE PYTHON-3.14.10- PYTHON-3.15.2- MACOS11.PKG AMD64.EXE 81.9 MB -->
![](https://cdn.nlark.com/yuque/0/2026/png/26153489/1795744755317-8a301aa1-7f33-43cc-96d9-4837ae92facf.png)

**运行安装向导（注意关键勾选）：**

+ 打开安装程序后，**务必勾选底部的 **`**Add python.exe to PATH**`（否则后续在 CMD/PowerShell 中可能找不到 `python` 命令）。
+ 常见日常使用可直接点 **Install now**；若想自定义安装路径（建议选全英文无空格路径，如 `C:\Python313`）或按需勾选组件，可点 **Customize installation** 按向导完成。
+ 安装完成后，若出现 **Disable path length limit** 按钮，建议点击解除 Windows 260 字符路径长度限制，能减少部分第三方库安装时的路径报错。



验证：

<!-- 这是一张图片，ocr 内容为：PS C:\WINDOWS\SYSTEM32\WINDOWSPOWERSHELL\VL.0> PYTHON -VERS1 ON PYTHON 3.8.8 PS C:\WINDOWS\SYSTEM32\WINDOWSPOWERSHELL\VL.0> PIP -VERSI ON PIP 21.0.1 FROM E:\ANACONDA3\LIB\SITE-PACKAGES\PIP (PYTHON 3.8) PS C:\WINDOWS\SYSTEM32\WINDOWSPOWERSHEL1\V1.0> -->
![](https://cdn.nlark.com/yuque/0/2026/png/26153489/1795744827698-1584bc37-8eb0-498b-8a07-29d9200e0ffe.png)

# mac
> 安装原则：优先使用brew包管理器安装部署，操作简单/一键安装，如果brew没有则通过官网安装
>

## brew
```java
方法一：官方源安装（推荐）
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
按提示输入密码，等待安装完成即可。

方法二：国内镜像源安装
/bin/zsh -c "$(curl -fsSL https://gitee.com/cunkai/HomebrewCN/raw/master/Homebrew.sh)"
脚本会提供中文菜单，根据提示选择你想要的镜像源即可。

验证安装：终端输入 brew --version ，若能正常显示版本号，就说明安装成功啦。
```

<!-- 这是一张图片，ocr 内容为：BREW--VERSION HOMEBREW 7.0.10-31-G332963D -->
![](https://cdn.nlark.com/yuque/0/2026/png/26153489/1795681680571-05b9e3f8-a0c9-4866-8b6c-1ba081abefc7.png)



## git
### 下载安装
一条命令：brew install git  

验证：git --version

### 基本配置
git config --global user.name "你的名字"

git config --global user.email "你的邮箱@example.com"

git config --list     # 查看配置信息          

which git    		  # 查看安装路径：/opt/homebrew/bin/git

                                                     

## Node.js
在 macOS 上安装 **Node.js**（会一并安装 `npm`），最推荐 **Homebrew**（单版本/日常开发省心）或 **nvm**（多项目需要频繁切换 Node 版本）。

安装命令：brew install node

<!-- 这是一张图片，ocr 内容为：NODE V25.9.0 [Y ! NPM. -V 11.12.1 -->
![](https://cdn.nlark.com/yuque/0/2026/png/26153489/1795744486375-94822ee3-af28-46e8-b0e7-984d5b7bac81.png)

## python
方式一：brew install python

方式二：官网

<!-- 这是一张图片，ocr 内容为：PYTHON TM SEARCH DONATE COMMUNITY ABOUT DOCUMENTATION DOWNLOADS SUCCESS STORIES NEWS DOWNLOAD THE LATEST VERSION FOR MACOS DOWNLOADPYTHON 3.15.2 LOOKING FOR PYTHON WITH A DIFFERENT OS?PYTHON FOR WINDOWS,  LINUX/UNIX, MACOS, ANDROID, IOS, OTE OS, OTHER WANT TO HELP TEST DEVELOPMENT VERSIONS OF PYTHON 3.16? PRE-RELEASES, DOCKER IMAGES -->
![](https://cdn.nlark.com/yuque/0/2026/png/26153489/1795744695289-b0fc93fe-8425-453a-86f5-7bbf8def1fe8.png)

# 资源库
下载软件注意mac、win版本



通过网盘分享的文件：AI工具分享

链接: [https://pan.baidu.com/s/15esnGjnbJ3me0fKGoApF7Q?pwd=mwnb](https://pan.baidu.com/s/15esnGjnbJ3me0fKGoApF7Q?pwd=mwnb) 提取码: mwnb



同志，欢迎你！

