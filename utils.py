"""
工具函数模块
包含文件和文件夹操作相关的辅助函数
"""
import os
from config import UPLOAD_FOLDER


def get_folders():
    """获取所有文件夹列表"""
    folders = ['root']
    if os.path.exists(UPLOAD_FOLDER):
        for item in os.listdir(UPLOAD_FOLDER):
            item_path = os.path.join(UPLOAD_FOLDER, item)
            if os.path.isdir(item_path):
                folders.append(item)
    return folders


def get_files_in_folder(folder_name='root'):
    """获取指定文件夹中的所有文件"""
    files = []
    folder_path = os.path.join(UPLOAD_FOLDER, folder_name) if folder_name != 'root' else UPLOAD_FOLDER
    
    if os.path.exists(folder_path):
        for f in os.listdir(folder_path):
            filepath = os.path.join(folder_path, f)
            if os.path.isfile(filepath):
                size = os.path.getsize(filepath)
                if size < 1024:
                    size_str = f"{size}B"
                elif size < 1024*1024:
                    size_str = f"{size/1024:.1f}KB"
                elif size < 1024*1024*1024:
                    size_str = f"{size/1024/1024:.1f}MB"
                else:
                    size_str = f"{size/1024/1024/1024:.1f}GB"
                files.append({'name': f, 'size': size_str})
    
    files.sort(key=lambda x: x['name'])
    return files


def format_file_size(size):
    """格式化文件大小"""
    if size < 1024:
        return f"{size}B"
    elif size < 1024*1024:
        return f"{size/1024:.1f}KB"
    elif size < 1024*1024*1024:
        return f"{size/1024/1024:.1f}MB"
    else:
        return f"{size/1024/1024/1024:.1f}GB"


def get_unique_filename(folder_path, filename):
    """获取唯一的文件名（避免重名）"""
    target_path = os.path.join(folder_path, filename)
    if not os.path.exists(target_path):
        return target_path
    
    counter = 1
    name, ext = os.path.splitext(filename)
    while os.path.exists(target_path):
        target_path = os.path.join(folder_path, f"{name}_{counter}{ext}")
        counter += 1
    return target_path


def move_file_to_folder(file_name, from_folder, to_folder):
    """移动文件到指定文件夹"""
    # 确定源路径
    if from_folder:
        source_path = os.path.join(UPLOAD_FOLDER, from_folder, file_name)
    else:
        source_path = os.path.join(UPLOAD_FOLDER, file_name)
    
    if not os.path.exists(source_path):
        return None, 'File not found'
    
    # 确定目标路径
    if to_folder:
        target_folder = os.path.join(UPLOAD_FOLDER, to_folder)
        os.makedirs(target_folder, exist_ok=True)
        target_path = get_unique_filename(target_folder, file_name)
    else:
        target_path = get_unique_filename(UPLOAD_FOLDER, file_name)
    
    try:
        os.rename(source_path, target_path)
        return True, None
    except Exception as e:
        return None, str(e)