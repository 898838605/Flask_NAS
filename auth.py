"""
认证模块
包含登录验证装饰器和相关功能
"""
from functools import wraps
from flask import redirect, session


def login_required(f):
    """登录验证装饰器"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'logged_in' not in session:
            return redirect('/login')
        return f(*args, **kwargs)
    return decorated_function