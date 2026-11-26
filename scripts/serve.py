"""阶段 5 演示服务：python scripts/serve.py [--host 127.0.0.1] [--port 18000] [--offline] [--replay-speed 1.0]

--offline 只用缓存（生成与意图识别都不发请求，缓存未命中时推送 error）。
DEEPSEEK_API_KEY 进程环境中没有时，依次读用户级环境变量（注册表 HKCU\Environment）和项目 .env。
"""
import argparse
import os
import socket
import sys
from pathlib import Path

os.environ.setdefault("PYTHONUTF8", "1")
ROOT = Path(__file__).resolve().parents[1]
if __package__ in (None, ""):
    sys.path.insert(0, str(ROOT))


def api_key():
    key = os.environ.get("DEEPSEEK_API_KEY")
    if key:
        return key
    if sys.platform == "win32":
        try:
            import winreg
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment") as handle:
                key = winreg.QueryValueEx(handle, "DEEPSEEK_API_KEY")[0]
        except OSError:
            key = None
        if key:
            return key
    env = ROOT / ".env"
    if env.exists():
        from dotenv import dotenv_values
        return dotenv_values(env).get("DEEPSEEK_API_KEY") or None
    return None


def port_free(host, port):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as probe:
        try:
            probe.bind((host, port))
        except OSError:
            return False
    return True


def main():
    parser = argparse.ArgumentParser(description="劳动争议 GraphRAG 问答系统演示服务")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=18000)
    parser.add_argument("--offline", action="store_true", help="只用缓存，不发任何 DeepSeek 请求")
    parser.add_argument("--replay-speed", type=float, default=1.0, help="缓存重放倍速，<=0 表示立即推送")
    parser.add_argument("--no-self-check", action="store_true", help="跳过示例题自检")
    args = parser.parse_args()
    if not port_free(args.host, args.port):
        raise SystemExit(f"端口 {args.port} 已被占用（{args.host}），请关闭占用的程序或用 --port 换一个端口。")

    key = None
    if args.offline:
        os.environ["HF_HUB_OFFLINE"] = "1"
    else:
        key = api_key()
        if key:
            os.environ["DEEPSEEK_API_KEY"] = key
        else:
            print("未找到 DEEPSEEK_API_KEY：只能使用缓存（未缓存的问题会提示生成服务不可用）。")

    import uvicorn
    from src.app.main import STATIC_DIR, create_app
    from src.app.service import QAService

    service = QAService(key=key, offline=args.offline, replay_speed=args.replay_speed)
    if not args.no_self_check:
        service.self_check()
    app = create_app(service)
    if not (STATIC_DIR / "index.html").is_file():
        print("前端未构建，请在 web 目录运行 npm run build（当前只提供 /api 接口）。")
    mode = "离线（只用缓存）" if args.offline else "在线"
    print(f"服务启动：http://{args.host}:{args.port}  模式：{mode}  重放倍速：{args.replay_speed}")
    uvicorn.run(app, host=args.host, port=args.port, workers=1, log_level="info")


if __name__ == "__main__":
    main()
