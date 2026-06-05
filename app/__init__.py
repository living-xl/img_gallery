import os
import secrets
from flask import Flask, session, request, redirect, url_for


def create_app(media_root, password=None):
    app = Flask(__name__)
    app.config['MEDIA_ROOT'] = media_root
    app.config['ITEMS_PER_PAGE'] = 20
    app.config['ACCESS_PASSWORD'] = password
    app.secret_key = secrets.token_hex(32)

    from app.routes.gallery import gallery_bp
    from app.routes.media import media_bp
    app.register_blueprint(gallery_bp)
    app.register_blueprint(media_bp)

    @app.before_request
    def check_auth():
        if app.config.get('ACCESS_PASSWORD') is None:
            return
        if request.endpoint == 'gallery.login':
            return
        if request.endpoint and request.endpoint.startswith('static'):
            return
        if session.get('authenticated'):
            return
        return redirect(url_for('gallery.login'))

    return app
