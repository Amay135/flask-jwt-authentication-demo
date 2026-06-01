from flask import Flask, request, jsonify
import jwt
import datetime

app = Flask(__name__)
SECRET_KEY = "amar_secret"

# === Login untuk buat token ===
@app.route('/login', methods=['POST'])
def login():
    data = request.get_json()

    # contoh validasi sederhana
    if data['username'] == 'amar' and data['password'] == '12345':
        # buat token JWT
        token = jwt.encode({
            'user': data['username'],
            'exp': datetime.datetime.utcnow() + datetime.timedelta(minutes=5)
        }, SECRET_KEY, algorithm='HS256')

        return jsonify({'token': token})

    return jsonify({'message': 'Username atau password salah!'}), 401


# === Endpoint yang butuh token ===
@app.route('/protected')
def protected():
    token = request.headers.get('Authorization')

    if not token:
        return jsonify({'message': 'Token tidak ditemukan!'}), 403

    try:
        # hapus prefix "Bearer " jika ada
        token = token.replace("Bearer ", "")
        data = jwt.decode(token, SECRET_KEY, algorithms=['HS256'])
        return jsonify({'message': 'Akses diterima!', 'user': data['user']})
    except jwt.ExpiredSignatureError:
        return jsonify({'message': 'Token kedaluwarsa!'}), 401
    except jwt.InvalidTokenError:
        return jsonify({'message': 'Token tidak valid!'}), 401


if __name__ == '__main__':
    app.run(debug=True)