<<<<<<< HEAD
# Termux NAS - 文件存储服务器

一个基于 Flask 的简单文件存储和管理系统。

## 项目结构

```
.
├── app.py                  # 主应用程序入口
├── config.py              # 配置文件
├── auth.py                # 认证模块（装饰器）
├── utils.py               # 工具函数模块
├── views.py               # 页面路由模块
├── api.py                 # API 路由模块
├── requirements.txt       # Python 依赖包
├── README.md             # 项目说明文档
└── nas_web/              # Web 前端文件
    ├── html/             # HTML 模板文件
    │   ├── login.html    # 登录页面
    │   └── main.html     # 主页面
    ├── css/              # 样式表文件
    │   ├── login.css     # 登录页面样式
    │   └── main.css      # 主页面样式
    └── js/               # JavaScript 文件
        ├── login.js      # 登录页面脚本
        └── main.js       # 主页面脚本
```

## 后端模块说明

### app.py
主应用入口，负责：
- 创建 Flask 应用实例
- 加载配置
- 注册所有路由
- 启动服务器

### config.py
集中管理所有配置：
- 密钥、上传路径、文件大小限制
- 用户名和密码
- 模板和静态文件路径

### auth.py
认证相关功能：
- `login_required` 装饰器
- 登录验证逻辑

### utils.py
工具函数集合：
- `get_folders()` - 获取文件夹列表
- `get_files_in_folder()` - 获取文件列表
- `format_file_size()` - 格式化文件大小
- `get_unique_filename()` - 生成唯一文件名
- `move_file_to_folder()` - 移动文件

### views.py
页面路由（View Routes）：
- `/login` - 登录页面
- `/logout` - 退出登录
- `/` - 主页（文件列表和上传）
- `/download/<filename>` - 文件下载
- `/delete/<filename>` - 文件删除

### api.py
API 接口（RESTful Routes）：
- `GET /api/folders` - 获取文件夹列表
- `POST /api/folders` - 创建文件夹
- `PUT /api/folders/<name>/rename` - 重命名文件夹
- `DELETE /api/folders/<name>` - 删除文件夹
- `POST /api/move` - 移动文件

## 功能特性

- ✅ 用户登录认证
- ✅ 文件上传（支持多文件）
- ✅ 文件下载
- ✅ 文件删除
- ✅ 文件夹管理（创建、重命名、删除）
- ✅ 文件移动到指定文件夹
- ✅ 上传文件到指定文件夹
- ✅ 响应式设计，支持移动端

## 安装和运行

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 运行服务器

```bash
python app.py
```

服务器将在 http://0.0.0.0:8080 启动

### 3. 默认登录信息

- 用户名：admin
- 密码：admin123

## 文件存储位置

上传的文件默认存储在：`/data/data/com.termux/files/home/storage`

可以在 `config.py` 中修改 `UPLOAD_FOLDER` 变量来更改存储路径。

## 技术栈

- **后端**: Python + Flask
- **前端**: HTML5 + CSS3 + JavaScript
- **图标**: Font Awesome 6.0
- **样式**: 自定义 CSS（渐变、阴影、动画效果）

## 模块依赖关系

```
app.py (主入口)
├── config.py (配置)
├── auth.py (认证)
├── utils.py (工具函数)
├── views.py (页面路由)
│   ├── auth.login_required
│   ├── utils.get_folders
│   └── utils.get_files_in_folder
└── api.py (API路由)
    ├── auth.login_required
    └── utils.*
```

## 注意事项

1. 首次运行会自动创建上传目录
2. 删除文件夹时，其中的文件会被移动到根目录
3. 同名文件会自动重命名（添加数字后缀）
4. 建议在正式使用时修改默认的 secret_key 和密码
5. 静态文件通过 `/static/` 路径访问（如 `/static/css/login.css`）

## 开发说明

### 添加新页面

1. 在 `nas_web/html/` 创建 HTML 文件
2. 在 `nas_web/css/` 创建对应的 CSS 文件
3. 在 `nas_web/js/` 创建对应的 JS 文件
4. 在 `views.py` 中添加路由

### 添加新 API

1. 在 `api.py` 中添加新的路由函数
2. 使用 `@login_required` 装饰器保护需要登录的接口
3. 返回 JSON 格式的响应

### 修改配置

所有配置都在 `config.py` 中集中管理，包括：
- 上传路径
- 文件大小限制
- 用户名密码
- 密钥
- 文件夹路径
=======
# Flask_NAS
>>>>>>> 74452eb41237da555b05e620095faa828559b72d
