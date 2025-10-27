from flask import Flask, request, jsonify
from flask_cors import CORS
from encrypt import aes_encrypt_str, aes_decrypt_str
import requests
import datetime
import os
import json

app = Flask(__name__)
CORS(app)  # 允许跨域请求

@app.route('/login', methods=['POST'])
def login():
    username = request.form.get('username')
    password = request.form.get('password')

    if not username or not password:
        return jsonify({"status": "error", "message": "用户名或密码不能为空"}), 400

    # 读取用户文件并比对
    users_path = os.path.join(os.path.dirname(__file__), 'users.json')
    try:
        if not os.path.exists(users_path):
            return jsonify({"status": "error", "message": "没有用户数据"}), 404
        with open(users_path, 'r', encoding='utf-8') as f:
            users = json.load(f)
    except Exception as e:
        return jsonify({"status": "error", "message": f"读取用户文件出错: {e}"}), 500

    # 查找用户名
    user = next((u for u in users if u.get('username') == username), None)
    if not user:
        return jsonify({"status": "error", "message": "用户名不存在"}), 404

    # 使用相同的加密函数对传入密码加密后比较
    try:
        encrypted_input = aes_encrypt_str(password)
    except Exception as e:
        return jsonify({"status": "error", "message": f"加密失败: {e}"}), 500

    if encrypted_input != user.get('password'):
        return jsonify({"status": "error", "message": "密码错误"}), 401

    # 验证通过，返回成功并告知前端跳转路径
    print(f"[+] 用户登录成功: {username}")
    return jsonify({"status": "success", "message": "登录成功", "redirect": "Game/index.html"})




@app.route('/register', methods=['POST'])
def register():
    """注册接口：接收表单 username/password，检查是否已存在用户名，若不存在则加密密码并保存至 users.json"""
    username = request.form.get('username')
    password = request.form.get('password')
    if not username or not password:
        return jsonify({"status":"error","message":"用户名或密码不能为空"}), 400

    # 读取现有用户
    users_path = os.path.join(os.path.dirname(__file__), 'users.json')
    try:
        import json
        if not os.path.exists(users_path):
            users = []
        else:
            with open(users_path, 'r', encoding='utf-8') as f:
                users = json.load(f)
    except Exception as e:
        return jsonify({"status":"error","message":f"读取用户文件出错: {e}"}), 500

    # 检查是否存在相同用户名
    for u in users:
        if u.get('username') == username:
            return jsonify({"status":"error","message":"用户名已存在"}), 409

    # 加密密码（使用现有加密函数）
    try:
        encrypted_password = aes_encrypt_str(password)
    except Exception as e:
        return jsonify({"status":"error","message":f"加密失败: {e}"}), 500

    # 保存用户
    users.append({
        "username": username,
        "password": encrypted_password
    })
    try:
        with open(users_path, 'w', encoding='utf-8') as f:
            json.dump(users, f, ensure_ascii=False, indent=2)
    except Exception as e:
        return jsonify({"status":"error","message":f"保存用户失败: {e}"}), 500

    print(f"[+] 新用户已注册: {username}")
    return jsonify({"status":"success","message":"注册成功"})


if __name__ == '__main__':
    app.run(debug=True, port=5000)

