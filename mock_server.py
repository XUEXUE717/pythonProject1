from flask import Flask, request, jsonify

app = Flask(__name__)


# 这是一个受保护的接口
@app.route('/api/secret', methods=['GET'])
def get_secret():
    # 1. 获取请求头里的 Authorization
    auth_header = request.headers.get('Authorization')

    # 2. 简单的校验逻辑：必须包含 "Bearer correct_token"
    if not auth_header or auth_header != 'Bearer correct_token':
        # 🔴 关键点：如果Token不对，直接返回 401
        return jsonify({"error": "Unauthorized! Token is missing or invalid."}), 401

    # 3. 如果Token对了，返回 200
    return jsonify({"message": "Success! Here is your secret data.", "data": [1, 2, 3]}), 200


if __name__ == '__main__':
    print("🎯 靶子已就绪！正在监听 http://127.0.0.1:5000")
    app.run(port=5000)