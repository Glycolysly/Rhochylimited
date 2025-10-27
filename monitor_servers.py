import requests
import subprocess
import time
import os
import sys
from pathlib import Path
import logging
from datetime import datetime

# 配置日志
def setup_logging():
    log_dir = Path(__file__).parent / "logs"
    log_dir.mkdir(exist_ok=True)
    
    # 配置主日志
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s [%(levelname)s] %(message)s',
        handlers=[
            logging.FileHandler(log_dir / "monitor.log"),
            logging.StreamHandler()
        ]
    )

def check_server(url, name):
    try:
        response = requests.get(url)
        return True
    except:
        logging.warning(f"{name} 未运行")
        return False

def start_server(script_name):
    script_path = Path(__file__).parent / "python_backend" / script_name
    log_dir = Path(__file__).parent / "logs"
    log_dir.mkdir(exist_ok=True)
    
    # 创建日志文件
    log_file = log_dir / f"{script_name.replace('.py', '')}.log"
    
    try:
        # 使用 Python 解释器路径
        python_path = sys.executable
        
        # 使用 subprocess.Popen 在后台运行服务器
        with open(log_file, 'a') as f:
            f.write(f"\n{'='*50}\n{datetime.now()} 服务启动\n{'='*50}\n")
            
            process = subprocess.Popen(
                [python_path, str(script_path)],
                stdout=f,
                stderr=f,
                # 在 Windows 上隐藏控制台窗口
                creationflags=subprocess.CREATE_NO_WINDOW if os.name == 'nt' else 0
            )
        
        logging.info(f"正在启动 {script_name}...")
        time.sleep(2)  # 等待服务器启动
        return True
    except Exception as e:
        logging.error(f"启动 {script_name} 失败: {str(e)}")
        return False

def main():
    # 设置日志
    setup_logging()
    logging.info("开始检查服务器状态...")
    
    # 检查并启动 app.py
    if not check_server("http://localhost:5000/", "加密服务器"):
        if start_server("app.py"):
            logging.info("加密服务器已启动")
    else:
        logging.info("加密服务器运行正常")
    
    # 检查并启动 server.py
    if not check_server("http://localhost:5001/", "接收服务器"):
        if start_server("server.py"):
            logging.info("接收服务器已启动")
    else:
        logging.info("接收服务器运行正常")
    
    logging.info("服务监控已启动，按 Ctrl+C 退出...")
    
    # 持续监控
    try:
        while True:
            time.sleep(30)  # 每30秒检查一次
            logging.info("检查服务器状态...")
            
            # 检查 app.py
            if not check_server("http://localhost:5000/", "加密服务器"):
                start_server("app.py")
            
            # 检查 server.py
            if not check_server("http://localhost:5001/", "接收服务器"):
                start_server("server.py")
    except KeyboardInterrupt:
        logging.info("监控服务已停止")

if __name__ == "__main__":
    main()