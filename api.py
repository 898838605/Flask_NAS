"""
API 路由模块
包含所有 API 接口
"""
from flask import jsonify, request
import os
import shutil
from config import UPLOAD_FOLDER
from auth import login_required
from utils import get_folders, get_unique_filename, move_file_to_folder


def register_api_routes(app):
    """注册 API 路由"""
    
    @app.route('/api/folders', methods=['GET'])
    @login_required
    def api_get_folders():
        """获取文件夹列表 API"""
        folders = get_folders()
        return jsonify(folders)
    
    @app.route('/api/folders', methods=['POST'])
    @login_required
    def api_create_folder():
        """创建文件夹 API"""
        folder_name = request.json.get('name', '').strip()
        if folder_name:
            folder_path = os.path.join(UPLOAD_FOLDER, folder_name)
            os.makedirs(folder_path, exist_ok=True)
            return jsonify({'success': True, 'message': 'Folder created successfully'})
        return jsonify({'success': False, 'message': 'Invalid folder name'})
    
    @app.route('/api/folders/<folder_name>/rename', methods=['PUT'])
    @login_required
    def api_rename_folder(folder_name):
        """重命名文件夹 API"""
        new_name = request.json.get('new_name', '').strip()
        if new_name and folder_name != 'root':
            old_path = os.path.join(UPLOAD_FOLDER, folder_name)
            new_path = os.path.join(UPLOAD_FOLDER, new_name)
            if os.path.exists(old_path):
                os.rename(old_path, new_path)
                return jsonify({'success': True, 'message': 'Folder renamed successfully'})
        return jsonify({'success': False, 'message': 'Failed to rename folder'})
    
    @app.route('/api/folders/<folder_name>', methods=['DELETE'])
    @login_required
    def api_delete_folder(folder_name):
        """删除文件夹 API"""
        if folder_name != 'root':
            folder_path = os.path.join(UPLOAD_FOLDER, folder_name)
            if os.path.exists(folder_path):
                # 将文件夹内的文件移动到根目录
                for item in os.listdir(folder_path):
                    item_path = os.path.join(folder_path, item)
                    if os.path.isfile(item_path):
                        target_path = get_unique_filename(UPLOAD_FOLDER, item)
                        os.rename(item_path, target_path)
                    elif os.path.isdir(item_path):
                        shutil.rmtree(item_path)
                os.rmdir(folder_path)
                return jsonify({'success': True, 'message': 'Folder deleted successfully'})
        return jsonify({'success': False, 'message': 'Failed to delete folder'})
    
    @app.route('/api/move', methods=['POST'])
    @login_required
    def api_move_file():
        """移动文件 API"""
        data = request.json
        file_name = data.get('file', '').strip()
        from_folder = data.get('from_folder', '').strip()
        to_folder = data.get('to_folder', '').strip()
        
        if not file_name:
            return jsonify({'success': False, 'message': 'Invalid file name'})
        
        success, error = move_file_to_folder(file_name, from_folder, to_folder)
        if success:
            return jsonify({'success': True, 'message': 'File moved successfully'})
        else:
            return jsonify({'success': False, 'message': error})