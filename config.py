"""
配置文件
包含应用的所有配置项
"""
import os

# Flask 配置
SECRET_KEY = 'your-secret-key-here'
UPLOAD_FOLDER = '/data/data/com.termux/files/home/storage'
MAX_CONTENT_LENGTH = 16 * 1024 * 1024 * 1024  # 16GB

# 用户认证
USERNAME = 'admin'
PASSWORD = 'admin123'

# 路径配置
TEMPLATE_FOLDER = 'nas_web/html'
STATIC_FOLDER = 'nas_web'
STATIC_URL_PATH = '/static'