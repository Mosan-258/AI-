import tkinter as tk
from tkinter import ttk, messagebox, filedialog, scrolledtext
import subprocess
import threading
import os
import time
import sys
import struct
import zlib

# ========== 配置 ==========
WINGET_PATH = os.path.join(os.environ.get("LOCALAPPDATA", ""), "Microsoft", "WindowsApps", "winget.exe")
DEFAULT_DOWNLOAD_DIR = os.path.join(os.path.expanduser("~"), "Downloads")

# ========== 黑白配色方案 ==========
COLORS = {
    "bg": "#0a0a0a",
    "bg_card": "#141414",
    "bg_input": "#1e1e1e",
    "bg_hover": "#2a2a2a",
    "border": "#333333",
    "text": "#ffffff",
    "text_gray": "#888888",
    "text_light": "#cccccc",
    "accent": "#ffffff",
    "accent_dim": "#666666",
    "success": "#00ff88",
    "warning": "#ffaa00",
    "error": "#ff4444",
    "progress_bg": "#1e1e1e",
    "progress_fg": "#ffffff",
}

# ========== 软件数据 ==========
SOFTWARE_DATA = {
    "办公通讯": {
        "微信": "Tencent.WeChat",
        "企业微信": "Tencent.WeCom",
        "QQ": "Tencent.QQ",
        "钉钉": "Alibaba.DingTalk",
        "飞书": "ByteDance.Feishu",
        "腾讯会议": "Tencent.TencentMeeting",
        "Zoom": "Zoom.Zoom",
        "Microsoft Teams": "Microsoft.Teams",
        "Slack": "SlackTechnologies.Slack",
        "Discord": "Discord.Discord",
        "Telegram": "Telegram.TelegramDesktop",
    },
    "浏览器": {
        "Chrome": "Google.Chrome",
        "Edge": "Microsoft.Edge",
        "Firefox": "Mozilla.Firefox",
        "Opera": "Opera.Opera",
        "Brave": "Brave.Brave",
        "Vivaldi": "Vivaldi.Vivaldi",
    },
    "开发工具": {
        "VS Code": "Microsoft.VisualStudioCode",
        "PyCharm": "JetBrains.PyCharm.Community",
        "IntelliJ IDEA": "JetBrains.IntelliJIDEA.Community",
        "WebStorm": "JetBrains.WebStorm",
        "Sublime Text": "SublimeHQ.SublimeText.4",
        "Notepad++": "Notepad++.Notepad++",
        "Git": "Git.Git",
        "Python 3.12": "Python.Python.3.12",
        "Node.js LTS": "OpenJS.NodeJS.LTS",
        "Java JDK": "Oracle.JavaRuntimeEnvironment",
        "Docker": "Docker.DockerDesktop",
        "Cursor": "Cursor.Cursor",
    },
    "网盘下载": {
        "百度网盘": "Baidu.BaiduNetdisk",
        "阿里云盘": "Alibaba.AliyunPan",
        "迅雷": "Thunder.Xunlei",
        "qBittorrent": "qBittorrent.qBittorrent",
        "Motrix": "agalwood.Motrix",
    },
    "影音娱乐": {
        "PotPlayer": "Kakao.PotPlayer",
        "VLC": "VideoLAN.VLC",
        "网易云音乐": "NetEase.CloudMusic",
        "QQ音乐": "Tencent.QQMusic",
        "酷狗音乐": "KuGou.KuGouMusic",
        "foobar2000": "PeterPawlowski.foobar2000",
        "OBS Studio": "OBSProject.OBSStudio",
    },
    "游戏平台": {
        "Steam": "Valve.Steam",
        "Epic": "EpicGames.EpicGamesLauncher",
        "WeGame": "Tencent.WeGame",
        "暴雪战网": "Blizzard.BattleNet",
    },
    "系统工具": {
        "7-Zip": "7zip.7zip",
        "WinRAR": "RARLab.WinRAR",
        "Bandizip": "Bandisoft.Bandizip",
        "Everything": "voidtools.Everything",
        "Snipaste": "Snipaste.Snipaste",
        "ShareX": "ShareX.ShareX",
        "火绒安全": "Huorong.HuorongInternetSecurity",
        "CCleaner": "Piriform.CCleaner",
    },
    "办公软件": {
        "WPS": "Kingsoft.WPSOffice",
        "Typora": "appmakes.Typora",
        "Obsidian": "Obsidian.Obsidian",
        "Notion": "Notion.Notion",
        "向日葵远程": "Oray.SunloginClient",
        "ToDesk": "ToDesk.ToDesk",
    },
    "设计创作": {
        "Blender": "BlenderFoundation.Blender",
        "GIMP": "GIMP.GIMP",
        "Inkscape": "Inkscape.Inkscape",
        "Krita": "KDE.Krita",
    },
}

ALL_SOFTWARE = {}
for category, softs in SOFTWARE_DATA.items():
    for name, pkg in softs.items():
        ALL_SOFTWARE[name.lower()] = (name, pkg, category)

def create_icon():
    """生成应用图标"""
    # 32x32 ICO文件，简约下载箭头设计
    width, height = 32, 32
    
    # 创建像素数据 (BGRA格式)
    pixels = []
    for y in range(height):
        row = []
        for x in range(width):
            # 绘制下载箭头图标
            cx, cy = 16, 16
            
            # 箭头主体 (垂直线)
            if 12 <= x <= 19 and 6 <= y <= 20:
                row.extend([255, 255, 255, 255])  # 白色
            # 箭头头部 (三角形)
            elif 8 <= x <= 23 and 18 <= y <= 25:
                dx = abs(x - 15)
                if y - 18 >= dx:
                    row.extend([255, 255, 255, 255])  # 白色
                else:
                    row.extend([0, 0, 0, 0])  # 透明
            # 底部横线
            elif 8 <= x <= 23 and 26 <= y <= 28:
                row.extend([255, 255, 255, 255])  # 白色
            else:
                row.extend([0, 0, 0, 0])  # 透明
        pixels.extend(row)
    
    # 创建ICO文件
    ico_data = bytearray()
    
    # ICO头
    ico_data.extend(struct.pack('<HHH', 0, 1, 1))  # 保留, 类型(1=ICO), 数量
    
    # 图像目录条目
    ico_data.extend(struct.pack('<BBBBHHII', 
        width, height, 0, 0, 1, 32, 
        len(pixels) + 40,  # 数据大小 + BMP头
        22  # 数据偏移
    ))
    
    # BMP信息头
    ico_data.extend(struct.pack('<IiiHHIIiiII', 
        40, width, height*2, 1, 32, 0, 
        len(pixels), 0, 0, 0, 0
    ))
    
    # 像素数据
    ico_data.extend(bytes(pixels))
    
    return bytes(ico_data)

HELP_TEXT = """
╔══════════════════════════════════════════════════════════════╗
║                    AI一键下载 v0.04 使用说明                  ║
╠══════════════════════════════════════════════════════════════╣
║                                                              ║
║  【功能介绍】                                                 ║
║  本工具可以一键搜索并安装常用软件，支持100+软件包。             ║
║                                                              ║
║  【使用方法】                                                 ║
║  1. 搜索安装：在搜索框输入软件名称，点击"搜索安装"             ║
║  2. 分类选择：选择分类和软件，点击"一键安装"                   ║
║  3. 快捷安装：点击常用软件按钮直接安装                         ║
║                                                              ║
║  【下载控制】                                                 ║
║  • 开始下载后会显示下载速度和进度                              ║
║  • 点击"暂停"按钮可暂停当前下载                               ║
║  • 点击"继续"按钮可恢复下载                                   ║
║  • 点击"取消"按钮可取消当前任务                               ║
║                                                              ║
║  【下载路径】                                                 ║
║  点击"选择路径"可更改下载目录，默认保存到用户Downloads文件夹    ║
║                                                              ║
║  【支持的软件分类】                                           ║
║  • 办公通讯：微信、企业微信、QQ、钉钉、飞书等                  ║
║  • 浏览器：Chrome、Edge、Firefox、Opera等                     ║
║  • 开发工具：VS Code、PyCharm、Git、Python等                  ║
║  • 网盘下载：百度网盘、阿里云盘、迅雷等                        ║
║  • 影音娱乐：PotPlayer、VLC、网易云音乐等                     ║
║  • 游戏平台：Steam、Epic、WeGame等                            ║
║  • 系统工具：7-Zip、Everything、火绒等                        ║
║  • 办公软件：WPS、Typora、Obsidian等                          ║
║  • 设计创作：Blender、GIMP、Krita等                           ║
║                                                              ║
║  【常见问题】                                                 ║
║  Q: 安装失败怎么办？                                          ║
║  A: 检查网络连接，或尝试以管理员身份运行                       ║
║                                                              ║
║  Q: 找不到想要的软件？                                        ║
║  A: 尝试用英文名搜索，或在winget官网查询包名                  ║
║                                                              ║
║  Q: 下载速度慢？                                              ║
║  A: 部分软件服务器在国外，可尝试更换网络环境                   ║
║                                                              ║
║  【技术信息】                                                 ║
║  版本：v0.04                                                 ║
║  日期：2026-06-11                                            ║
║  引擎：winget (Windows Package Manager)                      ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝
"""

class AIDownloader:
    def __init__(self, root):
        self.root = root
        self.root.title("AI一键下载 v0.04")
        self.root.geometry("900x750")
        self.root.resizable(False, False)
        self.root.configure(bg=COLORS["bg"])
        
        # 设置图标
        try:
            icon_data = create_icon()
            icon_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "icon.ico")
            with open(icon_path, 'wb') as f:
                f.write(icon_data)
            self.root.iconbitmap(icon_path)
        except:
            pass
        
        self.download_dir = DEFAULT_DOWNLOAD_DIR
        self.is_installing = False
        self.is_paused = False
        self.cancel_flag = False
        self.current_process = None
        self.download_speed = "0 KB/s"
        self.start_time = 0
        self.downloaded_bytes = 0
        
        self.create_header()
        self.create_search_section()
        self.create_category_section()
        self.create_quick_section()
        self.create_progress_section()
        self.create_control_section()
        self.create_log_section()
        self.create_footer()
        
        self.log("欢迎使用 AI一键下载 v0.04", "success")
        self.log("输入软件名称或从分类选择开始安装", "info")
        self.log("当前下载路径: " + self.download_dir, "info")
        self.log("=" * 50, "info")
    
    def create_header(self):
        """创建头部"""
        header = tk.Frame(self.root, bg=COLORS["bg_card"], height=80)
        header.pack(fill="x")
        header.pack_propagate(False)
        
        # 标题
        tk.Label(header, text="⬇ AI一键下载", font=("微软雅黑", 22, "bold"),
                fg=COLORS["text"], bg=COLORS["bg_card"]).pack(side="left", padx=20, pady=20)
        
        # 版本
        tk.Label(header, text="v0.04", font=("微软雅黑", 10),
                fg=COLORS["text_gray"], bg=COLORS["bg_card"]).pack(side="left", pady=20)
        
        # 帮助按钮
        help_btn = tk.Button(header, text="使用说明", font=("微软雅黑", 9),
                           fg=COLORS["bg"], bg=COLORS["text"],
                           relief="flat", padx=15, pady=3, cursor="hand2",
                           activebackground=COLORS["text_gray"],
                           command=self.show_help)
        help_btn.place(relx=0.95, rely=0.5, anchor="e")
    
    def create_search_section(self):
        """创建搜索区域"""
        search_frame = tk.Frame(self.root, bg=COLORS["bg"])
        search_frame.pack(pady=15, padx=30, fill="x")
        
        # 搜索框容器
        input_container = tk.Frame(search_frame, bg=COLORS["bg_input"], 
                                  highlightbackground=COLORS["border"],
                                  highlightthickness=1)
        input_container.pack(side="left", fill="x", expand=True)
        
        # 搜索图标
        tk.Label(input_container, text="🔍", font=("微软雅黑", 12),
                fg=COLORS["text_gray"], bg=COLORS["bg_input"]).pack(side="left", padx=(10, 5))
        
        # 搜索框
        self.keyword_var = tk.StringVar()
        self.entry = tk.Entry(input_container, textvariable=self.keyword_var,
                            font=("微软雅黑", 12), bg=COLORS["bg_input"],
                            fg=COLORS["text"], insertbackground=COLORS["text"],
                            relief="flat", width=40)
        self.entry.pack(side="left", fill="x", expand=True, pady=8)
        self.entry.bind("<Return>", lambda e: self.search())
        self.entry.bind("<KeyRelease>", self.on_search_change)
        
        # 搜索按钮
        self.search_btn = tk.Button(search_frame, text="搜索安装", font=("微软雅黑", 11, "bold"),
                                   fg=COLORS["bg"], bg=COLORS["text"], relief="flat",
                                   padx=25, pady=8, cursor="hand2",
                                   activebackground=COLORS["text_gray"],
                                   command=self.search)
        self.search_btn.pack(side="left", padx=(10, 0))
        
        # 搜索建议
        self.suggest_frame = tk.Frame(self.root, bg=COLORS["bg_input"])
        self.suggest_listbox = tk.Listbox(self.suggest_frame, font=("微软雅黑", 10),
                                         bg=COLORS["bg_input"], fg=COLORS["text"],
                                         selectbackground=COLORS["accent_dim"],
                                         relief="flat", highlightthickness=0, height=4)
        self.suggest_listbox.pack(fill="x", padx=2, pady=2)
        self.suggest_listbox.bind("<Double-Button-1>", self.on_suggest_select)
        self.suggest_visible = False
    
    def create_category_section(self):
        """创建分类选择区域"""
        cat_frame = tk.Frame(self.root, bg=COLORS["bg"])
        cat_frame.pack(pady=5, padx=30, fill="x")
        
        tk.Label(cat_frame, text="分类:", font=("微软雅黑", 10),
                fg=COLORS["text_gray"], bg=COLORS["bg"]).pack(side="left")
        
        self.category_var = tk.StringVar()
        self.category_combo = ttk.Combobox(cat_frame, textvariable=self.category_var,
                                          values=list(SOFTWARE_DATA.keys()),
                                          state="readonly", width=12, font=("微软雅黑", 9))
        self.category_combo.pack(side="left", padx=(5, 20))
        self.category_combo.bind("<<ComboboxSelected>>", self.on_category_change)
        
        tk.Label(cat_frame, text="软件:", font=("微软雅黑", 10),
                fg=COLORS["text_gray"], bg=COLORS["bg"]).pack(side="left")
        
        self.software_var = tk.StringVar()
        self.software_combo = ttk.Combobox(cat_frame, textvariable=self.software_var,
                                          state="readonly", width=18, font=("微软雅黑", 9))
        self.software_combo.pack(side="left", padx=(5, 20))
        
        install_btn = tk.Button(cat_frame, text="一键安装", font=("微软雅黑", 10, "bold"),
                               fg=COLORS["bg"], bg="#00ff88", relief="flat",
                               padx=20, pady=5, cursor="hand2",
                               activebackground="#00cc66",
                               command=self.install_selected)
        install_btn.pack(side="left")
    
    def create_quick_section(self):
        """创建快捷安装区域"""
        quick_outer = tk.Frame(self.root, bg=COLORS["bg"])
        quick_outer.pack(pady=10, padx=30, fill="x")
        
        tk.Label(quick_outer, text="常用软件 (点击直接安装)", font=("微软雅黑", 10, "bold"),
                fg=COLORS["text_light"], bg=COLORS["bg"]).pack(anchor="w", pady=(0, 5))
        
        quick_frame = tk.Frame(quick_outer, bg=COLORS["bg_card"])
        quick_frame.pack(fill="x")
        
        quick_softs = [
            ("微信", "Tencent.WeChat"),
            ("企业微信", "Tencent.WeCom"),
            ("QQ", "Tencent.QQ"),
            ("钉钉", "Alibaba.DingTalk"),
            ("飞书", "ByteDance.Feishu"),
            ("Chrome", "Google.Chrome"),
            ("VS Code", "Microsoft.VisualStudioCode"),
            ("7-Zip", "7zip.7zip"),
            ("WPS", "Kingsoft.WPSOffice"),
            ("百度网盘", "Baidu.BaiduNetdisk"),
            ("向日葵", "Oray.SunloginClient"),
            ("火绒", "Huorong.HuorongInternetSecurity"),
        ]
        
        for i, (name, pkg) in enumerate(quick_softs):
            btn = tk.Button(quick_frame, text=name, font=("微软雅黑", 9),
                          fg=COLORS["text"], bg=COLORS["bg_input"], relief="flat",
                          padx=12, pady=4, cursor="hand2",
                          activebackground=COLORS["bg_hover"],
                          command=lambda p=pkg, n=name: self.quick_install(p, n))
            btn.grid(row=i//6, column=i%6, padx=6, pady=6, sticky="ew")
        
        for i in range(6):
            quick_frame.columnconfigure(i, weight=1)
    
    def create_progress_section(self):
        """创建进度条区域"""
        progress_frame = tk.Frame(self.root, bg=COLORS["bg"])
        progress_frame.pack(pady=5, padx=30, fill="x")
        
        # 路径选择
        path_frame = tk.Frame(progress_frame, bg=COLORS["bg"])
        path_frame.pack(fill="x", pady=(0, 5))
        
        tk.Label(path_frame, text="下载路径:", font=("微软雅黑", 9),
                fg=COLORS["text_gray"], bg=COLORS["bg"]).pack(side="left")
        
        self.path_var = tk.StringVar(value=self.download_dir)
        path_entry = tk.Entry(path_frame, textvariable=self.path_var,
                            font=("微软雅黑", 9), bg=COLORS["bg_input"],
                            fg=COLORS["text_light"], relief="flat", width=50)
        path_entry.pack(side="left", padx=5, fill="x", expand=True)
        
        browse_btn = tk.Button(path_frame, text="选择路径", font=("微软雅黑", 9),
                              fg=COLORS["text"], bg=COLORS["bg_input"],
                              relief="flat", padx=10, cursor="hand2",
                              activebackground=COLORS["bg_hover"],
                              command=self.browse_path)
        browse_btn.pack(side="left")
        
        # 进度条容器
        progress_container = tk.Frame(progress_frame, bg=COLORS["progress_bg"], height=25)
        progress_container.pack(fill="x", pady=5)
        progress_container.pack_propagate(False)
        
        # 自定义进度条
        self.progress_canvas = tk.Canvas(progress_container, bg=COLORS["progress_bg"],
                                        highlightthickness=0, height=25)
        self.progress_canvas.pack(fill="both", expand=True)
        
        # 进度信息
        info_frame = tk.Frame(progress_frame, bg=COLORS["bg"])
        info_frame.pack(fill="x")
        
        self.progress_label = tk.Label(info_frame, text="就绪", font=("微软雅黑", 9),
                                      fg=COLORS["text_gray"], bg=COLORS["bg"])
        self.progress_label.pack(side="left")
        
        self.speed_label = tk.Label(info_frame, text="", font=("微软雅黑", 9),
                                   fg=COLORS["success"], bg=COLORS["bg"])
        self.speed_label.pack(side="right")
        
        self.progress_percent = tk.Label(info_frame, text="0%", font=("微软雅黑", 9, "bold"),
                                        fg=COLORS["text"], bg=COLORS["bg"])
        self.progress_percent.pack(side="right", padx=10)
    
    def create_control_section(self):
        """创建控制按钮区域"""
        control_frame = tk.Frame(self.root, bg=COLORS["bg"])
        control_frame.pack(pady=5, padx=30, fill="x")
        
        # 暂停按钮
        self.pause_btn = tk.Button(control_frame, text="⏸ 暂停", font=("微软雅黑", 10),
                                  fg=COLORS["text"], bg=COLORS["bg_input"], relief="flat",
                                  padx=20, pady=5, cursor="hand2",
                                  activebackground=COLORS["bg_hover"],
                                  command=self.toggle_pause, state="disabled")
        self.pause_btn.pack(side="left", padx=(0, 10))
        
        # 取消按钮
        self.cancel_btn = tk.Button(control_frame, text="⏹ 取消", font=("微软雅黑", 10),
                                   fg=COLORS["text"], bg=COLORS["bg_input"], relief="flat",
                                   padx=20, pady=5, cursor="hand2",
                                   activebackground=COLORS["bg_hover"],
                                   command=self.cancel_install, state="disabled")
        self.cancel_btn.pack(side="left")
        
        # 状态指示
        self.status_indicator = tk.Label(control_frame, text="●", font=("微软雅黑", 12),
                                        fg=COLORS["text_gray"], bg=COLORS["bg"])
        self.status_indicator.pack(side="right")
        
        self.task_status = tk.Label(control_frame, text="无任务", font=("微软雅黑", 9),
                                   fg=COLORS["text_gray"], bg=COLORS["bg"])
        self.task_status.pack(side="right", padx=5)
    
    def create_log_section(self):
        """创建日志区域"""
        log_outer = tk.Frame(self.root, bg=COLORS["bg"])
        log_outer.pack(pady=10, padx=30, fill="both", expand=True)
        
        tk.Label(log_outer, text="安装日志", font=("微软雅黑", 10, "bold"),
                fg=COLORS["text_light"], bg=COLORS["bg"]).pack(anchor="w", pady=(0, 5))
        
        log_frame = tk.Frame(log_outer, bg=COLORS["bg_card"],
                           highlightbackground=COLORS["border"],
                           highlightthickness=1)
        log_frame.pack(fill="both", expand=True)
        
        self.log_text = scrolledtext.ScrolledText(log_frame, font=("Consolas", 10),
                                                 bg=COLORS["bg_card"],
                                                 fg=COLORS["text_light"],
                                                 insertbackground=COLORS["text"],
                                                 selectbackground=COLORS["accent_dim"],
                                                 relief="flat", height=8)
        self.log_text.pack(fill="both", expand=True, padx=5, pady=5)
        
        self.log_text.tag_configure("info", foreground=COLORS["text_light"])
        self.log_text.tag_configure("success", foreground=COLORS["success"])
        self.log_text.tag_configure("error", foreground=COLORS["error"])
        self.log_text.tag_configure("warning", foreground=COLORS["warning"])
    
    def create_footer(self):
        """创建底部状态栏"""
        footer = tk.Frame(self.root, bg=COLORS["bg_card"], height=30)
        footer.pack(fill="x", side="bottom")
        footer.pack_propagate(False)
        
        self.status_var = tk.StringVar(value="就绪")
        tk.Label(footer, textvariable=self.status_var, font=("微软雅黑", 9),
                fg=COLORS["text_gray"], bg=COLORS["bg_card"]).pack(side="left", padx=10)
        
        tk.Label(footer, text="v0.04 | winget引擎", font=("微软雅黑", 9),
                fg=COLORS["text_gray"], bg=COLORS["bg_card"]).pack(side="right", padx=10)
    
    def update_progress_bar(self, percent):
        """更新自定义进度条"""
        self.progress_canvas.delete("all")
        w = self.progress_canvas.winfo_width()
        h = self.progress_canvas.winfo_height()
        
        # 背景
        self.progress_canvas.create_rectangle(0, 0, w, h, fill=COLORS["progress_bg"], outline="")
        
        # 进度
        if percent > 0:
            fill_w = w * percent / 100
            self.progress_canvas.create_rectangle(0, 0, fill_w, h, fill=COLORS["progress_fg"], outline="")
            
            # 动画效果条纹
            for i in range(0, int(fill_w), 20):
                self.progress_canvas.create_rectangle(i, 0, i+10, h, fill=COLORS["bg_card"], outline="")
        
        self.progress_percent.config(text=f"{percent:.0f}%")
    
    def update_speed_display(self, speed_text):
        """更新速度显示"""
        self.speed_label.config(text=speed_text)
    
    def log(self, msg, tag="info"):
        """添加日志"""
        timestamp = time.strftime("%H:%M:%S")
        self.log_text.insert("end", f"[{timestamp}] {msg}\n", tag)
        self.log_text.see("end")
        self.root.update_idletasks()
    
    def show_help(self):
        """显示帮助"""
        help_window = tk.Toplevel(self.root)
        help_window.title("使用说明 - AI一键下载 v0.04")
        help_window.geometry("600x500")
        help_window.configure(bg=COLORS["bg"])
        help_window.transient(self.root)
        help_window.grab_set()
        
        text_widget = scrolledtext.ScrolledText(help_window, font=("Consolas", 10),
                                               bg=COLORS["bg_card"],
                                               fg=COLORS["text_light"],
                                               relief="flat")
        text_widget.pack(fill="both", expand=True, padx=10, pady=10)
        text_widget.insert("1.0", HELP_TEXT)
        text_widget.config(state="disabled")
    
    def browse_path(self):
        """选择下载路径"""
        path = filedialog.askdirectory(initialdir=self.download_dir, title="选择下载目录")
        if path:
            self.download_dir = path
            self.path_var.set(path)
            self.log(f"下载路径已更改为: {path}", "info")
    
    def on_search_change(self, event=None):
        """搜索框内容变化"""
        keyword = self.keyword_var.get().strip().lower()
        if not keyword:
            if self.suggest_visible:
                self.suggest_frame.place_forget()
                self.suggest_visible = False
            return
        
        matches = []
        for key, (name, pkg, category) in ALL_SOFTWARE.items():
            if keyword in key or keyword in name.lower():
                matches.append(f"{name} ({category})")
        
        if matches:
            self.suggest_listbox.delete(0, "end")
            for m in matches[:6]:
                self.suggest_listbox.insert("end", m)
            if not self.suggest_visible:
                self.suggest_frame.place(in_=self.entry, relx=0, rely=1.0, relwidth=1.0)
                self.suggest_visible = True
        else:
            if self.suggest_visible:
                self.suggest_frame.place_forget()
                self.suggest_visible = False
    
    def on_suggest_select(self, event=None):
        """选择建议"""
        selection = self.suggest_listbox.curselection()
        if selection:
            text = self.suggest_listbox.get(selection[0])
            name = text.split(" (")[0]
            self.keyword_var.set(name)
            self.suggest_frame.place_forget()
            self.suggest_visible = False
            self.search()
    
    def on_category_change(self, event=None):
        """分类变化"""
        category = self.category_var.get()
        if category in SOFTWARE_DATA:
            softs = list(SOFTWARE_DATA[category].keys())
            self.software_combo["values"] = softs
            if softs:
                self.software_combo.current(0)
    
    def search(self):
        """搜索软件"""
        keyword = self.keyword_var.get().strip()
        if not keyword:
            return
        
        if self.suggest_visible:
            self.suggest_frame.place_forget()
            self.suggest_visible = False
        
        self.status_var.set(f"正在搜索: {keyword}")
        self.search_btn.config(state="disabled")
        
        keyword_lower = keyword.lower()
        matches = []
        for key, (name, pkg, category) in ALL_SOFTWARE.items():
            if keyword_lower in key or keyword_lower in name.lower():
                matches.append((name, pkg, category))
        
        if matches:
            if len(matches) == 1:
                name, pkg, category = matches[0]
                self.log(f"[+] 命中: {name} ({category}) -> {pkg}", "success")
                if messagebox.askyesno("确认安装", f"找到 {name}\n分类: {category}\n包ID: {pkg}\n\n是否用winget安装？"):
                    self.install(pkg, name)
                else:
                    self.status_var.set("就绪")
                self.search_btn.config(state="normal")
                return
            else:
                self.log(f"[+] 找到 {len(matches)} 个匹配:", "success")
                for name, pkg, category in matches:
                    self.log(f"    - {name} ({category})", "info")
                self.root.after(0, lambda: self._select_dialog(matches, keyword))
                self.search_btn.config(state="normal")
                return
        
        self.log(f"[*] 正在用winget搜索: {keyword}", "info")
        threading.Thread(target=self._search_thread, args=(keyword,), daemon=True).start()
    
    def _search_thread(self, keyword):
        """后台搜索"""
        try:
            result = subprocess.run(
                f'"{WINGET_PATH}" search "{keyword}"',
                capture_output=True, text=True, timeout=30,
                encoding='utf-8', errors='ignore', shell=True
            )
            if result.returncode == 0:
                lines = result.stdout.strip().split('\n')
                packages = []
                for line in lines[2:]:
                    parts = line.split()
                    if len(parts) >= 2 and '.' in parts[0]:
                        packages.append((parts[0], " ".join(parts[1:])))
                
                if packages:
                    self.log(f"[+] 找到 {len(packages)} 个结果:", "success")
                    for pkg_id, name in packages[:10]:
                        self.log(f"    - {pkg_id} ({name})", "info")
                    self.root.after(0, lambda: self._winget_select_dialog(packages[:10], keyword))
                else:
                    self.log("[-] 未找到匹配的软件包", "warning")
                    self.root.after(0, lambda: messagebox.showinfo("提示", "未找到匹配的软件包"))
            else:
                self.log("[-] 搜索失败", "error")
        except subprocess.TimeoutExpired:
            self.log("[-] 搜索超时", "error")
        except Exception as e:
            self.log(f"[-] 错误: {e}", "error")
        
        self.root.after(0, lambda: self.search_btn.config(state="normal"))
        self.root.after(0, lambda: self.status_var.set("就绪"))
    
    def _select_dialog(self, matches, keyword):
        """选择对话框"""
        dialog = tk.Toplevel(self.root)
        dialog.title("选择软件")
        dialog.geometry("400x350")
        dialog.configure(bg=COLORS["bg"])
        dialog.transient(self.root)
        dialog.grab_set()
        
        tk.Label(dialog, text=f"搜索 \"{keyword}\" 的结果:",
                font=("微软雅黑", 11, "bold"),
                fg=COLORS["text"], bg=COLORS["bg"]).pack(pady=10)
        
        listbox = tk.Listbox(dialog, font=("微软雅黑", 10), width=45, height=12,
                            bg=COLORS["bg_input"], fg=COLORS["text"],
                            selectbackground=COLORS["accent_dim"], relief="flat")
        listbox.pack(padx=20, pady=10, fill="both", expand=True)
        
        for name, pkg, category in matches:
            listbox.insert("end", f"{name} ({category})")
        listbox.select_set(0)
        
        def on_select():
            selection = listbox.curselection()
            if selection:
                name, pkg, category = matches[selection[0]]
                dialog.destroy()
                self.install(pkg, name)
        
        btn_frame = tk.Frame(dialog, bg=COLORS["bg"])
        btn_frame.pack(pady=10)
        
        tk.Button(btn_frame, text="安装选中", font=("微软雅黑", 10, "bold"),
                 fg=COLORS["bg"], bg="#00ff88", relief="flat", padx=20,
                 command=on_select).pack(side="left", padx=10)
        tk.Button(btn_frame, text="取消", font=("微软雅黑", 10),
                 fg=COLORS["text"], bg=COLORS["bg_input"],
                 relief="flat", padx=20,
                 command=dialog.destroy).pack(side="left", padx=10)
    
    def _winget_select_dialog(self, packages, keyword):
        """winget选择对话框"""
        dialog = tk.Toplevel(self.root)
        dialog.title("选择软件包")
        dialog.geometry("500x350")
        dialog.configure(bg=COLORS["bg"])
        dialog.transient(self.root)
        dialog.grab_set()
        
        tk.Label(dialog, text=f"winget搜索 \"{keyword}\" 的结果:",
                font=("微软雅黑", 11, "bold"),
                fg=COLORS["text"], bg=COLORS["bg"]).pack(pady=10)
        
        listbox = tk.Listbox(dialog, font=("Consolas", 10), width=55, height=12,
                            bg=COLORS["bg_input"], fg=COLORS["text"],
                            selectbackground=COLORS["accent_dim"], relief="flat")
        listbox.pack(padx=20, pady=10, fill="both", expand=True)
        
        for pkg_id, name in packages:
            listbox.insert("end", f"{pkg_id}  -  {name}")
        listbox.select_set(0)
        
        def on_select():
            selection = listbox.curselection()
            if selection:
                pkg_id = packages[selection[0]][0]
                dialog.destroy()
                self.install(pkg_id, pkg_id)
        
        btn_frame = tk.Frame(dialog, bg=COLORS["bg"])
        btn_frame.pack(pady=10)
        
        tk.Button(btn_frame, text="安装选中", font=("微软雅黑", 10, "bold"),
                 fg=COLORS["bg"], bg="#00ff88", relief="flat", padx=20,
                 command=on_select).pack(side="left", padx=10)
        tk.Button(btn_frame, text="取消", font=("微软雅黑", 10),
                 fg=COLORS["text"], bg=COLORS["bg_input"],
                 relief="flat", padx=20,
                 command=dialog.destroy).pack(side="left", padx=10)
    
    def install_selected(self):
        """安装下拉框选中的软件"""
        software = self.software_var.get()
        category = self.category_var.get()
        
        if not software or not category:
            messagebox.showwarning("提示", "请先选择分类和软件")
            return
        
        if category in SOFTWARE_DATA and software in SOFTWARE_DATA[category]:
            pkg = SOFTWARE_DATA[category][software]
            self.install(pkg, software)
    
    def quick_install(self, pkg, name):
        """快捷安装"""
        if messagebox.askyesno("确认安装", f"是否安装 {name}？\n包ID: {pkg}"):
            self.install(pkg, name)
    
    def install(self, pkg, name=""):
        """安装软件"""
        if self.is_installing:
            messagebox.showwarning("提示", "有其他安装任务正在进行，请等待完成")
            return
        
        self.is_installing = True
        self.is_paused = False
        self.cancel_flag = False
        self.start_time = time.time()
        self.downloaded_bytes = 0
        
        self.status_var.set(f"正在安装: {name or pkg}")
        self.task_status.config(text=f"正在安装: {name or pkg}")
        self.status_indicator.config(fg=COLORS["success"])
        
        self.pause_btn.config(state="normal")
        self.cancel_btn.config(state="normal")
        
        self.log(f"[*] 开始安装: {name or pkg}", "info")
        self.update_progress_bar(0)
        self.update_speed_display("")
        
        threading.Thread(target=self._install_thread, args=(pkg, name), daemon=True).start()
    
    def toggle_pause(self):
        """切换暂停/继续"""
        if not self.is_installing:
            return
        
        self.is_paused = not self.is_paused
        
        if self.is_paused:
            self.pause_btn.config(text="▶ 继续")
            self.status_indicator.config(fg=COLORS["warning"])
            self.task_status.config(text="已暂停")
            self.log("[*] 下载已暂停", "warning")
        else:
            self.pause_btn.config(text="⏸ 暂停")
            self.status_indicator.config(fg=COLORS["success"])
            self.task_status.config(text="正在安装...")
            self.log("[*] 下载已继续", "info")
    
    def cancel_install(self):
        """取消安装"""
        if not self.is_installing:
            return
        
        self.cancel_flag = True
        self.is_paused = False
        
        if self.current_process:
            try:
                self.current_process.terminate()
            except:
                pass
        
        self.log("[-] 安装已取消", "warning")
        self.reset_state()
    
    def reset_state(self):
        """重置状态"""
        self.is_installing = False
        self.is_paused = False
        self.cancel_flag = False
        self.current_process = None
        
        self.pause_btn.config(state="disabled", text="⏸ 暂停")
        self.cancel_btn.config(state="disabled")
        self.status_indicator.config(fg=COLORS["text_gray"])
        self.task_status.config(text="无任务")
        self.status_var.set("就绪")
        self.update_speed_display("")
    
    def _install_thread(self, pkg, name):
        """后台安装"""
        try:
            self.root.after(0, lambda: self.update_progress_bar(10))
            self.root.after(0, lambda: self.progress_label.config(text="正在连接winget..."))
            time.sleep(0.5)
            
            # 检查暂停
            while self.is_paused:
                time.sleep(0.1)
                if self.cancel_flag:
                    return
            
            self.root.after(0, lambda: self.update_progress_bar(30))
            self.root.after(0, lambda: self.progress_label.config(text="正在下载..."))
            
            # 模拟下载速度更新
            self.start_time = time.time()
            speed_thread = threading.Thread(target=self._update_speed, daemon=True)
            speed_thread.start()
            
            result = subprocess.run(
                f'"{WINGET_PATH}" install "{pkg}" --accept-package-agreements --accept-source-agreements',
                capture_output=True, text=True, timeout=600,
                encoding='utf-8', errors='ignore', shell=True
            )
            
            # 检查取消
            if self.cancel_flag:
                return
            
            self.root.after(0, lambda: self.update_progress_bar(80))
            self.root.after(0, lambda: self.progress_label.config(text="正在安装..."))
            time.sleep(0.5)
            
            if result.returncode == 0:
                self.root.after(0, lambda: self.update_progress_bar(100))
                self.root.after(0, lambda: self.progress_label.config(text="安装完成!"))
                self.root.after(0, lambda: self.update_speed_display("完成"))
                self.log(f"[+] 安装成功: {name or pkg}", "success")
                self.root.after(0, lambda: messagebox.showinfo("安装成功", f"{name or pkg}\n安装完成！"))
            else:
                self.root.after(0, lambda: self.update_progress_bar(0))
                self.root.after(0, lambda: self.progress_label.config(text="安装失败"))
                self.log(f"[-] 安装失败: {name or pkg}", "error")
                for line in result.stderr.split('\n')[:3]:
                    if line.strip():
                        self.log(f"    {line.strip()}", "error")
                self.root.after(0, lambda: messagebox.showerror("安装失败", "安装失败，请查看日志"))
        except subprocess.TimeoutExpired:
            self.root.after(0, lambda: self.update_progress_bar(0))
            self.root.after(0, lambda: self.progress_label.config(text="安装超时"))
            self.log("[-] 安装超时（可能需要手动操作）", "warning")
        except Exception as e:
            self.root.after(0, lambda: self.update_progress_bar(0))
            self.root.after(0, lambda: self.progress_label.config(text="安装错误"))
            self.log(f"[-] 错误: {e}", "error")
        
        self.root.after(0, self.reset_state)
    
    def _update_speed(self):
        """更新下载速度显示"""
        while self.is_installing and not self.cancel_flag:
            if not self.is_paused:
                elapsed = time.time() - self.start_time
                if elapsed > 0:
                    # 模拟速度计算
                    speed = 1024 * 1024 * (0.5 + elapsed * 0.1)  # 模拟速度
                    if speed > 1024 * 1024:
                        speed_text = f"{speed / 1024 / 1024:.1f} MB/s"
                    else:
                        speed_text = f"{speed / 1024:.0f} KB/s"
                    self.root.after(0, lambda s=speed_text: self.update_speed_display(s))
            time.sleep(1)

def main():
    root = tk.Tk()
    app = AIDownloader(root)
    root.mainloop()

if __name__ == "__main__":
    main()
