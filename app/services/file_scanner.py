import os
from app.config import MEDIA_EXTENSIONS, IMAGE_EXTENSIONS, VIDEO_EXTENSIONS


def get_media_type(filename):
    ext = os.path.splitext(filename)[1].lower()
    if ext in IMAGE_EXTENSIONS:
        return 'image'
    elif ext in VIDEO_EXTENSIONS:
        return 'video'
    return None


def scan_directory(abs_path):
    if not os.path.isdir(abs_path):
        return [], []

    dirs = []
    files = []

    try:
        entries = sorted(os.listdir(abs_path))
    except PermissionError:
        return [], []

    for entry in entries:
        full_path = os.path.join(abs_path, entry)
        if os.path.isdir(full_path):
            dirs.append(entry)
        elif os.path.isfile(full_path):
            ext = os.path.splitext(entry)[1].lower()
            if ext in MEDIA_EXTENSIONS:
                media_type = get_media_type(entry)
                files.append({
                    'name': entry,
                    'type': media_type,
                    'size': os.path.getsize(full_path),
                })

    return dirs, files


def has_media_files(abs_path):
    if not os.path.isdir(abs_path):
        return False

    try:
        for root, _, files in os.walk(abs_path):
            for f in files:
                ext = os.path.splitext(f)[1].lower()
                if ext in MEDIA_EXTENSIONS:
                    return True
    except PermissionError:
        pass

    return False


def scan_tree(abs_path):
    """递归扫描目录，返回树结构（仅包含子文件夹）"""
    if not os.path.isdir(abs_path):
        return []
    try:
        entries = sorted(os.listdir(abs_path))
    except PermissionError:
        return []
    result = []
    for entry in entries:
        full_path = os.path.join(abs_path, entry)
        if os.path.isdir(full_path):
            children = scan_tree(full_path)
            result.append({'name': entry, 'children': children})
    return result
