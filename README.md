# 图片画廊 (Image Gallery)

基于 Flask 的多用户图片/视频画廊 Web 应用。每个用户拥有独立的文件夹空间，支持目录树浏览、文件上传、全屏预览。

## 功能特性

- **多用户隔离**：登录时输入用户名和密码，每个用户只能访问自己的文件夹
- **自动创建目录**：首次登录的用户会自动创建对应文件夹
- **左右分栏布局**：左侧文件夹目录树，右侧展示选中文件夹的内容
- **右键操作菜单**：
  - 📁 创建子文件夹
  - 📤 上传文件（仅支持图片和视频）
- **文件上传**：支持多文件批量上传，上传后自动刷新
- **目录树**：支持展开/折叠，自动定位到当前浏览的文件夹
- **全屏预览**：点击图片/视频打开 Lightbox，左右箭键切换，ESC 关闭
- **双击全屏**：双击媒体文件进入浏览器全屏模式
- **响应式布局**：适配桌面和移动端

## 支持的媒体格式

**图片**: jpg, jpeg, png, gif, bmp, webp, svg, ico, tiff

**视频**: mp4, avi, mov, mkv, webm, flv, wmv, m4v

## 安装

```bash
pip install -r requirements.txt
```

## 使用

```bash
python run.py --path /path/to/images --password your_password
```

### 参数说明

| 参数 | 说明 | 默认值 |
|------|------|--------|
| `--path`, `-p` | 图片根目录路径（必填） | - |
| `--password` | 访问密码（必填） | - |
| `--port` | 服务端口 | 5000 |
| `--host` | 监听地址 | 0.0.0.0 |
| `--debug` | 开启调试模式 | 关闭 |

### 示例

```bash
# 使用默认端口
python run.py -p D:\photos --password mysecret

# 指定端口
python run.py -p /home/user/pictures --password 123456 --port 8080

# 开启调试模式
python run.py -p ./images --password abc --debug
```

启动后在浏览器访问 `http://localhost:5000`。

## 目录结构说明

图片根目录下按用户名建立子文件夹，每个用户登录后只能看到自己的内容：

```
D:\photos\                  ← --path 指定的根目录
├── alice\                  ← 用户 alice 的空间
│   ├── 旅行照片\
│   │   ├── beach.jpg
│   │   └── sunset.mp4
│   └── 日常\
├── bob\                    ← 用户 bob 的空间
│   └── 家庭\
└── charlie\                ← 用户 charlie 首次登录时自动创建
```

## 项目结构

```
img_gallery/
├── app/
│   ├── __init__.py          # Flask 应用工厂、认证中间件
│   ├── config.py            # 媒体格式定义
│   ├── routes/
│   │   ├── gallery.py       # 画廊路由（登录、目录树、内容、上传）
│   │   └── media.py         # 媒体文件服务
│   ├── services/
│   │   └── file_scanner.py  # 文件扫描（目录遍历、树结构构建）
│   ├── static/
│   │   ├── css/style.css    # 样式（分栏布局、目录树、右键菜单）
│   │   └── js/gallery.js    # Lightbox 预览、键盘导航
│   └── templates/
│       ├── base.html        # 基础模板（导航栏、退出按钮）
│       ├── login.html       # 登录页（用户名 + 密码）
│       ├── gallery.html     # 主页面（左右分栏、目录树、右键菜单）
│       ├── viewer.html      # 媒体文件列表页
│       └── error.html       # 错误页面
├── run.py                   # 启动入口
├── requirements.txt
└── README.md
```
