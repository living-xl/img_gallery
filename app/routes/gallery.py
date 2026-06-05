import os
import math
from flask import Blueprint, render_template, current_app, abort, request, redirect, url_for, session, jsonify
from app.services.file_scanner import scan_directory, scan_tree

gallery_bp = Blueprint('gallery', __name__)


@gallery_bp.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('gallery.login'))


@gallery_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        pwd = request.form.get('password', '')
        if not username:
            return render_template('login.html', error='请输入用户名')
        if pwd != current_app.config.get('ACCESS_PASSWORD'):
            return render_template('login.html', error='密码错误')
        user_dir = os.path.join(current_app.config['MEDIA_ROOT'], username)
        if not os.path.isdir(user_dir):
            os.makedirs(user_dir)
        session['authenticated'] = True
        session['username'] = username
        return redirect(url_for('gallery.index'))
    return render_template('login.html')


@gallery_bp.route('/create_folder', methods=['POST'])
def create_folder():
    current_path = request.form.get('current_path', '')
    folder_name = request.form.get('folder_name', '').strip()
    if not folder_name or '/' in folder_name or '\\' in folder_name:
        return jsonify({'ok': False, 'msg': '文件夹名称无效'})
    abs_path = safe_path(current_path)
    new_dir = os.path.join(abs_path, folder_name)
    if os.path.exists(new_dir):
        return jsonify({'ok': False, 'msg': '文件夹已存在'})
    os.makedirs(new_dir)
    return jsonify({'ok': True})


@gallery_bp.route('/upload', methods=['POST'])
def upload_file():
    current_path = request.form.get('current_path', '')
    file = request.files.get('file')
    if not file or not file.filename:
        return jsonify({'ok': False, 'msg': '未选择文件'})
    ext = os.path.splitext(file.filename)[1].lower()
    from app.config import MEDIA_EXTENSIONS
    if ext not in MEDIA_EXTENSIONS:
        return jsonify({'ok': False, 'msg': '不支持的文件类型'})
    abs_path = safe_path(current_path)
    save_path = os.path.join(abs_path, file.filename)
    file.save(save_path)
    return jsonify({'ok': True})


@gallery_bp.route('/api/tree')
def api_tree():
    media_root = current_app.config['MEDIA_ROOT']
    username = session.get('username', '')
    user_dir = os.path.join(media_root, username)
    tree = scan_tree(user_dir)
    return jsonify(tree)


@gallery_bp.route('/api/content')
def api_content():
    subpath = request.args.get('path', '')
    abs_path = safe_path(subpath)
    if not os.path.isdir(abs_path):
        return jsonify({'dirs': [], 'files': [], 'current_path': subpath})
    dirs, files = scan_directory(abs_path)
    media_root = current_app.config['MEDIA_ROOT']
    username = session.get('username', '')
    prefix = os.path.join(media_root, username)
    prefix_norm = os.path.normpath(prefix)
    abs_norm = os.path.normpath(abs_path)
    rel = os.path.relpath(abs_norm, prefix_norm)
    if rel == '.':
        rel = ''
    file_list = []
    for f in files:
        media_path = (username + '/' + rel + '/' + f['name']) if rel else (username + '/' + f['name'])
        media_path = media_path.replace('\\', '/')
        file_list.append({
            'name': f['name'],
            'type': f['type'],
            'url': url_for('media.serve_media', filepath=media_path)
        })
    return jsonify({'dirs': dirs, 'files': file_list, 'current_path': rel.replace('\\', '/')})


def safe_path(subpath=''):
    media_root = current_app.config['MEDIA_ROOT']
    username = session.get('username', '')
    user_root = os.path.normpath(os.path.join(media_root, username))
    abs_path = os.path.normpath(os.path.join(user_root, subpath))
    if not abs_path.startswith(user_root):
        abort(403)
    return abs_path


def build_breadcrumbs(subpath):
    username = session.get('username', '首页')
    crumbs = [{'name': username, 'url': url_for('gallery.index')}]
    if subpath:
        parts = subpath.replace('\\', '/').split('/')
        for i, part in enumerate(parts):
            path = '/'.join(parts[:i + 1])
            crumbs.append({
                'name': part,
                'url': url_for('gallery.browse', subpath=path)
            })
    return crumbs


@gallery_bp.route('/')
def index():
    media_root = current_app.config['MEDIA_ROOT']
    username = session.get('username', '')
    user_dir = os.path.join(media_root, username)
    if not os.path.isdir(user_dir):
        return render_template('error.html', message=f'用户目录不存在: {username}')
    return render_template('gallery.html')


@gallery_bp.route('/browse/<path:subpath>')
def browse(subpath):
    abs_path = safe_path(subpath)
    if not os.path.isdir(abs_path):
        abort(404)

    dirs, files = scan_directory(abs_path)

    per_page = current_app.config['ITEMS_PER_PAGE']
    page = request.args.get('page', 1, type=int)
    total = len(files)
    total_pages = max(1, math.ceil(total / per_page)) if total > 0 else 1
    page = max(1, min(page, total_pages))
    start = (page - 1) * per_page
    end = start + per_page
    page_files = files[start:end] if files else []

    return render_template('gallery.html',
                           dirs=dirs,
                           files=page_files,
                           all_files_count=total,
                           page=page,
                           total_pages=total_pages,
                           breadcrumbs=build_breadcrumbs(subpath),
                           current_path=subpath)


@gallery_bp.route('/view/<path:subpath>')
def view(subpath):
    abs_path = safe_path(subpath)
    if not os.path.isdir(abs_path):
        abort(404)

    _, files = scan_directory(abs_path)
    if not files:
        abort(404)

    per_page = current_app.config['ITEMS_PER_PAGE']
    page = request.args.get('page', 1, type=int)
    total = len(files)
    total_pages = max(1, math.ceil(total / per_page))
    page = max(1, min(page, total_pages))
    start = (page - 1) * per_page
    end = start + per_page
    page_files = files[start:end]

    return render_template('viewer.html',
                           files=page_files,
                           page=page,
                           total_pages=total_pages,
                           total=total,
                           breadcrumbs=build_breadcrumbs(subpath),
                           current_path=subpath)
