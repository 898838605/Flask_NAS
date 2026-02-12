// Main page JavaScript
let currentFolder = '';

function updateSelectedFiles(input) {
    const selectedFiles = document.getElementById('selectedFiles');
    if (input.files.length > 0) {
        const fileNames = Array.from(input.files).map(file => file.name).join(', ');
        selectedFiles.textContent = fileNames.substring(0, 100) + (fileNames.length > 100 ? '...' : '');
    } else {
        selectedFiles.textContent = '未选择文件';
    }
}

function switchFolder(folderName) {
    currentFolder = folderName;
    // Update active tab
    document.querySelectorAll('.folder-tab').forEach(tab => {
        tab.classList.remove('active');
    });
    event.currentTarget.classList.add('active');
    
    // Update upload folder select
    document.getElementById('uploadFolder').value = folderName;
    
    // Reload page with folder parameter
    window.location.href = folderName ? '/?folder=' + encodeURIComponent(folderName) : '/';
}

function createFolder() {
    const folderName = document.getElementById('newFolderName').value.trim();
    if (!folderName) {
        alert('请输入文件夹名称');
        return;
    }
    
    fetch('/api/folders', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({name: folderName})
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            alert('文件夹创建成功');
            location.reload();
        } else {
            alert('创建失败：' + data.message);
        }
    })
    .catch(error => {
        console.error('Error:', error);
        alert('创建失败');
    });
}

function renameFolder(oldName) {
    const newName = prompt('请输入新的文件夹名称：', oldName);
    if (!newName || newName === oldName) return;
    
    fetch('/api/folders/' + encodeURIComponent(oldName) + '/rename', {
        method: 'PUT',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({new_name: newName})
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            alert('文件夹重命名成功');
            location.reload();
        } else {
            alert('重命名失败：' + data.message);
        }
    })
    .catch(error => {
        console.error('Error:', error);
        alert('重命名失败');
    });
}

function deleteFolder(folderName) {
    if (!confirm('确定要删除文件夹 "' + folderName + '" 吗？\n文件夹内的文件将被移动到根目录。')) {
        return;
    }
    
    fetch('/api/folders/' + encodeURIComponent(folderName), {
        method: 'DELETE'
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            alert('文件夹删除成功');
            location.reload();
        } else {
            alert('删除失败：' + data.message);
        }
    })
    .catch(error => {
        console.error('Error:', error);
        alert('删除失败');
    });
}

function moveFile(fileName, targetFolder) {
    fetch('/api/move', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({
            file: fileName,
            from_folder: currentFolder,
            to_folder: targetFolder
        })
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            alert('文件移动成功');
            location.reload();
        } else {
            alert('移动失败：' + data.message);
        }
    })
    .catch(error => {
        console.error('Error:', error);
        alert('移动失败');
    });
}

// Set initial folder from URL when DOM is loaded
document.addEventListener('DOMContentLoaded', function() {
    const urlParams = new URLSearchParams(window.location.search);
    const folderFromUrl = urlParams.get('folder');
    if (folderFromUrl) {
        currentFolder = folderFromUrl;
        const uploadFolder = document.getElementById('uploadFolder');
        if (uploadFolder) {
            uploadFolder.value = folderFromUrl;
        }
    }
});