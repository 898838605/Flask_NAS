"""
页面路由模块
包含所有页面相关的路由
"""
from flask import render_template, request, redirect, session, send_from_directory
import os
from config import UPLOAD_FOLDER, USERNAME, PASSWORD
from auth import login_required
from utils import get_folders, get_files_in_folder


def register_view_routes(app):
    """注册页面路由"""
    
    @app.route('/login', methods=['GET', 'POST'])
    def login():
        """登录页面"""
        if request.method == 'POST':
            if request.form['username'] == USERNAME and request.form['password'] == PASSWORD:
                session['logged_in'] = True
                return redirect('/')
            return 'Login failed', 401
        return render_template('login.html')
    
    @app.route('/logout')
    def logout():
        """退出登录"""
        session.pop('logged_in', None)
        return redirect('/login')
    
    @app.route('/', methods=['GET', 'POST'])
    @login_required
    def index():
        """主页"""
        # 处理文件上传
        if request.method == 'POST' and 'file' in request.files:
            files = request.files.getlist('file')
            folder_name = request.form.get('folder', 'root')
            target_folder = UPLOAD_FOLDER if folder_name == 'root' else os.path.join(UPLOAD_FOLDER, folder_name)
            os.makedirs(target_folder, exist_ok=True)
            
            for file in files:
                if file.filename:
                    filepath = os.path.join(target_folder, file.filename)
                    file.save(filepath)
        
        # 获取当前文件夹
        current_folder = request.args.get('folder', 'root')
        folders = get_folders()
        files = get_files_in_folder(current_folder)
        
        return render_template('main.html', files=files, folders=folders, current_folder=current_folder)
    
    @app.route('/download/<filename>')
    @login_required
    def download(filename):
        """下载文件"""
        folder = request.args.get('folder', '')
        if folder:
            filepath = os.path.join(UPLOAD_FOLDER, folder, filename)
            if os.path.exists(filepath):
                return send_from_directory(os.path.join(UPLOAD_FOLDER, folder), filename, as_attachment=True)
        return send_from_directory(UPLOAD_FOLDER, filename, as_attachment=True)
    
    @app.route('/delete/<filename>')
    @login_required
    def delete(filename):
        """删除文件"""
        folder = request.args.get('folder', '')
        if folder:
            filepath = os.path.join(UPLOAD_FOLDER, folder, filename)
            if os.path.exists(filepath):
                os.remove(filepath)
                return redirect('/?folder=' + folder)
        filepath = os.path.join(UPLOAD_FOLDER, filename)
        if os.path.exists(filepath):
            os.remove(filepath)
        return redirect('/')