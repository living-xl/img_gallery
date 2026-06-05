import os
import mimetypes
from flask import Blueprint, send_file, current_app, abort

media_bp = Blueprint('media', __name__)

mimetypes.add_type('video/mp4', '.mp4')
mimetypes.add_type('video/x-msvideo', '.avi')
mimetypes.add_type('video/quicktime', '.mov')
mimetypes.add_type('video/x-matroska', '.mkv')
mimetypes.add_type('video/webm', '.webm')


@media_bp.route('/media/<path:filepath>')
def serve_media(filepath):
    media_root = current_app.config['MEDIA_ROOT']
    abs_path = os.path.normpath(os.path.join(media_root, filepath))
    if not abs_path.startswith(os.path.normpath(media_root)):
        abort(403)
    if not os.path.isfile(abs_path):
        abort(404)

    mime_type, _ = mimetypes.guess_type(abs_path)
    if mime_type is None:
        mime_type = 'application/octet-stream'

    return send_file(abs_path, mimetype=mime_type)
