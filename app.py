# -*- coding: utf-8 -*-
"""
Termux NAS - 文件存储服务器
主应用入口文件
"""
from flask import Flask
import os

# 导入配置
from config import (
    SECRET_KEY, UPLOAD_FOLDER, MAX_CONTENT_LENGTH,
    TEMPLATE_FOLDER, STATIC_FOLDER, STATIC_URL_PATH
)

# 导入路由注册函数
from views import register_view_routes
from api import register_api_routes


def create_app():
    """创建 Flask 应用实例"""
    app = Flask(
        __name__,
        template_folder=TEMPLATE_FOLDER,
        static_folder=STATIC_FOLDER,
        static_url_path=STATIC_URL_PATH
    )
    
    # 配置应用
    app.secret_key = SECRET_KEY
    app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
    app.config['MAX_CONTENT_LENGTH'] = MAX_CONTENT_LENGTH
    
    # 确保上传目录存在
    os.makedirs(UPLOAD_FOLDER, exist_ok=True)
    
    # 注册路由
    register_view_routes(app)
    register_api_routes(app)
    
    return app


# 创建应用实例
app = create_app()

if __name__ == '__main__':
    from config import USERNAME, PASSWORD
    print(f"NAS started: http://0.0.0.0:8080")
    print(f"Username: {USERNAME}")
    print(f"Password: {PASSWORD}")
    app.run(host='0.0.0.0', port=8080, debug=True, threaded=True)