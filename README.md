# AI一键下载 v0.04

一款基于 Windows Package Manager (winget) 的智能软件下载管理器，支持 100+ 常用软件的一键搜索和安装。

![版本](https://img.shields.io/badge/版本-v0.04-blue)
![平台](https://img.shields.io/badge/平台-Windows-lightgrey)
![License](https://img.shields.io/badge/License-MIT-green)

## 功能特点

- 🔍 **智能搜索** - 支持中英文软件名称搜索
- 📦 **分类管理** - 10大软件分类，100+常用软件
- ⚡ **一键安装** - 快捷按钮直接安装常用软件
- ⏸️ **下载控制** - 支持暂停、继续、取消操作
- 📊 **进度显示** - 实时显示下载进度和速度
- 🎨 **黑白界面** - 简约现代的黑白风格设计
- 📁 **自定义路径** - 可选择下载和安装目录

## 软件分类

| 分类 | 软件示例 |
|------|----------|
| 办公通讯 | 微信、企业微信、QQ、钉钉、飞书、腾讯会议 |
| 浏览器 | Chrome、Edge、Firefox、Opera、Brave |
| 开发工具 | VS Code、PyCharm、IDEA、Git、Python、Node.js |
| 网盘下载 | 百度网盘、阿里云盘、迅雷、qBittorrent |
| 影音娱乐 | PotPlayer、VLC、网易云音乐、QQ音乐 |
| 游戏平台 | Steam、Epic、WeGame、暴雪战网 |
| 系统工具 | 7-Zip、WinRAR、Everything、火绒安全 |
| 办公软件 | WPS、Typora、Obsidian、Notion、向日葵 |
| 设计创作 | Blender、GIMP、Inkscape、Krita |

## 使用方法

### 方式一：直接运行（推荐）

下载 `AI一键下载v0.04.exe`，双击即可运行，无需安装 Python 环境。

### 方式二：源码运行

```bash
# 确保已安装 Python 3.8+
pip install tkinter
python AI一键下载.py
```

### 方式三：自行打包

```bash
pip install pyinstaller
pyinstaller --onefile --windowed --name "AI一键下载" AI一键下载.py
```

## 使用说明

1. **搜索安装**
   - 在搜索框输入软件名称（中文或英文）
   - 点击"搜索安装"按钮
   - 从搜索结果中选择软件
   - 确认安装

2. **分类选择**
   - 选择软件分类
   - 选择具体软件
   - 点击"一键安装"

3. **快捷安装**
   - 点击常用软件区域的按钮
   - 确认后直接安装

4. **下载控制**
   - 暂停：暂停当前下载
   - 继续：恢复下载
   - 取消：取消当前任务

5. **路径设置**
   - 点击"选择路径"更改下载目录
   - 默认保存到用户 Downloads 文件夹

## 系统要求

- Windows 10/11
- 已安装 winget（Windows 10 1709 及以上版本自带）

## 常见问题

**Q: 提示找不到 winget？**
A: 请确保 Windows 版本为 10 1709 或更高，或从 Microsoft Store 安装 App Installer。

**Q: 安装失败怎么办？**
A: 
- 检查网络连接
- 尝试以管理员身份运行
- 确认软件包名正确

**Q: 下载速度慢？**
A: 部分软件服务器在国外，可尝试更换网络环境或使用代理。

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

## 致谢

- [winget](https://github.com/microsoft/winget-cli) - Windows Package Manager
- [PyInstaller](https://pyinstaller.org/) - Python 打包工具
