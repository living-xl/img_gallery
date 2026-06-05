import argparse
import os
from app import create_app


def main():
    parser = argparse.ArgumentParser(description='图片画廊 - 启动Web服务')
    parser.add_argument('--path', '-p', required=True, help='图片文件夹路径')
    parser.add_argument('--port', default=5000, type=int, help='服务端口 (默认: 5000)')
    parser.add_argument('--host', default='0.0.0.0', help='监听地址 (默认: 0.0.0.0)')
    parser.add_argument('--password', required=True, help='访问密码')
    parser.add_argument('--debug', action='store_true', help='开启调试模式')
    args = parser.parse_args()

    media_root = os.path.abspath(args.path)
    if not os.path.isdir(media_root):
        print(f'错误: 目录不存在 - {media_root}')
        return

    app = create_app(media_root, args.password)
    print(f'图片画廊已启动')
    print(f'媒体目录: {media_root}')
    print(f'访问地址: http://localhost:{args.port}')
    app.run(host=args.host, port=args.port, debug=args.debug)


if __name__ == '__main__':
    main()
