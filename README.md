# AI一键下载 v0.04 / AI One-Click Downloader v0.04

> 🤖 这是一个 AI 练手项目，整个开发过程由 AI 辅助完成，从需求分析、代码编写到打包发布，体验了一把 AI 编程的魅力。代码可能不够优雅，但胜在能用！欢迎学习交流~
>
> 🤖 This is an AI practice project. The entire development process was assisted by AI, from requirement analysis, code writing to packaging and publishing. The code may not be elegant enough, but it works! Welcome to learn and exchange~

一款基于 Windows Package Manager (winget) 的智能软件下载管理器，支持 100+ 常用软件的一键搜索和安装。

An intelligent software download manager based on Windows Package Manager (winget), supporting one-click search and installation of 100+ commonly used software.

![版本](https://img.shields.io/badge/版本-v0.04-blue)
![平台](https://img.shields.io/badge/平台-Windows-lightgrey)
![License](https://img.shields.io/badge/License-MIT-green)

## 功能特点 / Features

- 🔍 **智能搜索** - 支持中英文软件名称搜索 / Smart Search - Search by Chinese or English software names
- 📦 **分类管理** - 10大软件分类，100+常用软件 / Category Management - 10 categories, 100+ software
- ⚡ **一键安装** - 快捷按钮直接安装常用软件 / One-Click Install - Quick buttons for common software
- ⏸️ **下载控制** - 支持暂停、继续、取消操作 / Download Control - Pause, resume, cancel support
- 📊 **进度显示** - 实时显示下载进度和速度 / Progress Display - Real-time progress and speed
- 🎨 **黑白界面** - 简约现代的黑白风格设计 / Black & White UI - Minimalist modern design
- 📁 **自定义路径** - 可选择下载和安装目录 / Custom Path - Choose download directory

## 软件分类 / Software Categories

| 分类 / Category | 软件示例 / Examples |
|------|----------|
| 办公通讯 / Office & Chat | 微信、企业微信、QQ、钉钉、飞书、腾讯会议 / WeChat, WeCom, QQ, DingTalk, Feishu, Tencent Meeting |
| 浏览器 / Browser | Chrome、Edge、Firefox、Opera、Brave |
| 开发工具 / Dev Tools | VS Code、PyCharm、IDEA、Git、Python、Node.js |
| 网盘下载 / Cloud & Download | 百度网盘、阿里云盘、迅雷、qBittorrent / Baidu Netdisk, Alibaba Drive, Xunlei |
| 影音娱乐 / Media | PotPlayer、VLC、网易云音乐、QQ音乐 / NetEase Music, QQ Music |
| 游戏平台 / Gaming | Steam、Epic、WeGame、暴雪战网 / Battle.net |
| 系统工具 / System Tools | 7-Zip、WinRAR、Everything、火绒安全 / Huorong Security |
| 办公软件 / Office | WPS、Typora、Obsidian、Notion、向日葵 / Sunlogin |
| 设计创作 / Design | Blender、GIMP、Inkscape、Krita |

## 使用方法 / Getting Started

### 方式一：直接运行（推荐）/ Option 1: Direct Run (Recommended)

下载 `AI一键下载v0.04.exe`，双击即可运行，无需安装 Python 环境。
Download `AI一键下载v0.04.exe` and double-click to run. No Python installation required.

### 方式二：源码运行 / Option 2: Run from Source

```bash
# 确保已安装 Python 3.8+ / Ensure Python 3.8+ is installed
pip install tkinter
python AI一键下载.py
```

### 方式三：自行打包 / Option 3: Build Yourself

```bash
pip install pyinstaller
pyinstaller --onefile --windowed --name "AI一键下载" AI一键下载.py
```

## 使用说明 / Usage

1. **搜索安装 / Search & Install**
   - 在搜索框输入软件名称（中文或英文）/ Enter software name in search box (Chinese or English)
   - 点击"搜索安装"按钮 / Click "Search" button
   - 从搜索结果中选择软件 / Select software from results
   - 确认安装 / Confirm installation

2. **分类选择 / Category Selection**
   - 选择软件分类 / Select software category
   - 选择具体软件 / Select specific software
   - 点击"一键安装" / Click "One-Click Install"

3. **快捷安装 / Quick Install**
   - 点击常用软件区域的按钮 / Click buttons in common software area
   - 确认后直接安装 / Confirm to install directly

4. **下载控制 / Download Control**
   - 暂停：暂停当前下载 / Pause: Pause current download
   - 继续：恢复下载 / Resume: Resume download
   - 取消：取消当前任务 / Cancel: Cancel current task

5. **路径设置 / Path Settings**
   - 点击"选择路径"更改下载目录 / Click "Browse" to change download directory
   - 默认保存到用户 Downloads 文件夹 / Default: user's Downloads folder

## 系统要求 / System Requirements

- Windows 10/11
- 已安装 winget（Windows 10 1709 及以上版本自带）/ winget installed (built-in for Windows 10 1709+)

## 常见问题 / FAQ

**Q: 提示找不到 winget？/ "winget not found"?**
A: 请确保 Windows 版本为 10 1709 或更高，或从 Microsoft Store 安装 App Installer。
A: Ensure Windows version is 10 1709 or higher, or install App Installer from Microsoft Store.

**Q: 安装失败怎么办？/ Installation failed?**
A: 
- 检查网络连接 / Check network connection
- 尝试以管理员身份运行 / Try running as administrator
- 确认软件包名正确 / Verify package name is correct

**Q: 下载速度慢？/ Slow download speed?**
A: 部分软件服务器在国外，可尝试更换网络环境或使用代理。
A: Some software servers are overseas. Try changing network or using a proxy.

## 技术栈

- Python 3.x
- tkinter (GUI)
- winget (Windows Package Manager)
- PyInstaller (打包)

## 更新日志

### v0.04 (2026-06-11)
- 新增下载速度显示
- 新增暂停/继续功能
- 新增取消功能
- 界面改为黑白风格
- 添加应用图标
- 优化进度条显示

### v0.03 (2026-06-11)
- 新增使用说明
- 新增下载进度条
- 新增下载路径选择
- 界面美化

### v0.02 (2026-06-11)
- 新增软件分类
- 新增下拉选择
- 新增更多软件

### v0.01 (2026-06-11)
- 初始版本
- 基础搜索和安装功能

## 许可证

MIT License

## 作者

- GitHub: [Mosan-258](https://github.com/Mosan-258)

## 关于本项目 / About This Project

这是一个 **AI 练手项目**，主要目的：
This is an **AI practice project** with the following goals:

- 🎯 学习 Python GUI 开发（tkinter）/ Learn Python GUI development (tkinter)
- 🎯 体验 AI 辅助编程的工作流 / Experience AI-assisted programming workflow
- 🎯 了解 Windows 包管理器（winget）的使用 / Learn Windows Package Manager (winget)
- 🎯 练习 PyInstaller 打包和 GitHub 发布 / Practice PyInstaller packaging and GitHub publishing

**开发过程 / Development Process:**
- 需求分析 → AI 辅助设计功能架构 / Requirement analysis → AI-assisted architecture design
- 代码实现 → AI 生成基础代码，人工调试优化 / Code implementation → AI generates base code, human debugs and optimizes
- 界面设计 → 多次迭代，从简陋到现在的黑白风格 / UI design → Multiple iterations, from simple to current B&W style
- 打包发布 → PyInstaller 一键打包成 exe / Packaging → PyInstaller one-click build to exe

**心得体会 / Lessons Learned:**
- AI 编程确实能大幅提高效率，尤其是写重复性代码 / AI programming significantly improves efficiency, especially for repetitive code
- 但调试和细节优化还是需要人工介入 / But debugging and fine-tuning still require human intervention
- 整体开发时间从几天缩短到几小时，效率提升明显 / Overall development time reduced from days to hours

如果你也在学习编程，不妨试试让 AI 当你的编程搭档！
If you're learning programming, try making AI your coding partner!

## 开发规范 / Development Guidelines

> 基于 Andrej Karpathy 的 AI 编程指南 / Based on Andrej Karpathy's AI coding guidelines
>
> 原文：[andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills)

### 1. 先思考再编码 / Think Before Coding

**不要假设，不要隐藏困惑，展示权衡。**

- 明确说明你的假设，不确定就问
- 如果存在多种解释，全部列出，不要默默选择
- 如果有更简单的方案，说出来
- 如果有不清楚的地方，停下来，说明困惑之处

### 2. 简单优先 / Simplicity First

**最少代码解决问题，不做投机性设计。**

- 不做超出需求的功能
- 不为只用一次的代码创建抽象
- 不添加未要求的"灵活性"或"可配置性"
- 不为不可能的场景添加错误处理
- 如果200行能缩成50行，就重写

### 3. 精确修改 / Surgical Changes

**只改必须改的，只清理自己造成的混乱。**

- 不要"顺手优化"相邻的代码、注释或格式
- 不要重构没有问题的代码
- 匹配现有代码风格，即使你会用不同的方式写
- 如果发现不相关的死代码，提一下但不要删除

### 4. 目标驱动 / Goal-Driven Execution

**定义成功标准，循环直到验证通过。**

将任务转化为可验证的目标：
- "添加验证" → "为无效输入写测试，然后让测试通过"
- "修复bug" → "写一个能复现bug的测试，然后修复它"
- "重构X" → "确保重构前后测试都通过"

---

## 致谢

- [winget](https://github.com/microsoft/winget-cli) - Windows Package Manager
- [PyInstaller](https://pyinstaller.org/) - Python 打包工具
