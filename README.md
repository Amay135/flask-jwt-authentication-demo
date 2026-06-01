# Flask JWT Authentication Demo

Proyek ini merupakan implementasi sederhana autentikasi menggunakan JSON Web Token (JWT) pada Flask. User dapat melakukan login untuk mendapatkan token JWT, kemudian menggunakan token tersebut untuk mengakses endpoint yang dilindungi.

## Fitur

- Login menggunakan username dan password
- Generate JWT Token
- Validasi JWT Token
- Protected Route
- Penanganan Token Expired
- Penanganan Invalid Token

## Teknologi

- Python
- Flask
- PyJWT

## Instalasi

### 1. Clone Repository

```bash
git clone https://github.com/username/flask-jwt-authentication-demo.git
cd flask-jwt-authentication-demo
```

### 2. Buat Virtual Environment (Opsional)

```bash
python -m venv venv
```

Aktivasi virtual environment:

Windows:

```bash
venv\Scripts\activate
```

Linux/MacOS:

```bash
source venv/bin/activate
```

### 3. Install Dependency

```bash
pip install flask pyjwt
```

Atau menggunakan requirements.txt:

```bash
pip install -r requirements.txt
```

## Menjalankan Aplikasi

```bash
python app.py
```

Server akan berjalan di:

```text
http://127.0.0.1:5000
```

---

## Endpoint API

### Login

**POST** `/login`

Request Body:

```json
{
  "username": "amar",
  "password": "12345"
}
```

Response:

```json
{
  "token": "your_jwt_token"
}
```

---

### Protected Route

**GET** `/protected`

Header:

```text
Authorization: Bearer your_jwt_token
```

Response:

```json
{
  "message": "Akses diterima!",
  "user": "amar"
}
```

---

## Struktur Proyek

```text
flask-jwt-authentication-demo/
│
├── app.py
├── README.md
└── requirements.txt
```

## Contoh Pengujian Menggunakan Postman

### 1. Login

Kirim request POST ke:

```text
http://127.0.0.1:5000/login
```

Body:

```json
{
  "username": "amar",
  "password": "12345"
}
```

Salin token yang diperoleh.

### 2. Akses Protected Route

Kirim request GET ke:

```text
http://127.0.0.1:5000/protected
```

Tambahkan Header:

```text
Authorization: Bearer <token>
```

---

## Catatan

- Token berlaku selama 5 menit.
- Secret key masih disimpan langsung di source code dan hanya untuk kebutuhan pembelajaran.
- Untuk aplikasi produksi, gunakan environment variable untuk menyimpan secret key.

## Lisensi

Project ini dibuat untuk tujuan pembelajaran dan pengembangan aplikasi Flask dengan JWT Authentication.
