from flask import Flask, request, jsonify
from flask_cors import CORS
import json

app = Flask(__name__)
app.config['JSON_AS_ASCII'] = False  # 支持中文输出

# 允许跨域请求
CORS(app)

@app.route('/server/receive', methods=['POST'])
def receive_data():
    try:
        data = request.get_json()
        
        # 将接收到的数据保存到文件中
        with open('received_data.json', 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
            
        print(f"[+] 服务器接收到加密数据:")
        print(f"加密用户名: {data.get('encrypted_username')}")
        print(f"加密密码: {data.get('encrypted_password')}")
        
        return jsonify({
            "status": "success",
            "message": "数据已成功保存到服务器"
        })
        
    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        })

if __name__ == '__main__':
    app.run(port=5001, debug=True)