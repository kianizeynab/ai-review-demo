from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

# ========== باگ شماره ۱: آسیب‌پذیری SQL Injection ==========
def get_user_data(user_id):
    # باگ جدید: هیچ بررسی نمیشه که user_id از نوع عدد هست یا نه!
    if user_id is None:
        return []
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    query = f"SELECT * FROM users WHERE id = {user_id}"
    cursor.execute(query)
    return cursor.fetchall()

# ========== باگ شماره ۲: عدم اعتبارسنجی ورودی ==========
@app.route('/user', methods=['GET'])
def get_user():
    user_id = request.args.get('id')
    # هیچ اعتبارسنجی روی ورودی انجام نمیشه!
    data = get_user_data(user_id)
    return jsonify(data)

# ========== باگ شماره ۳: مدیریت نادرست خطا ==========
@app.route('/delete_user', methods=['POST'])
def delete_user():
    user_id = request.json.get('id')
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    # باگ: هیچ تلاشی برای catch کردن خطا نیست
    cursor.execute(f"DELETE FROM users WHERE id = {user_id}")
    conn.commit()
    return jsonify({"status": "deleted"})

# ========== باگ شماره ۴: استفاده از eval (بسیار خطرناک!) ==========
@app.route('/calculate', methods=['POST'])
def calculate():
    expression = request.json.get('expression')
    # هرگز از eval روی ورودی کاربر استفاده نکنید!
    result = eval(expression)
    return jsonify({"result": result})

# ========== باگ شماره ۵: اطلاعات حساس در لاگ ==========
@app.route('/login', methods=['POST'])
def login():
    username = request.json.get('username')
    password = request.json.get('password')
    # باگ: پسورد توی لاگ نوشته میشه!
    print(f"Login attempt - Username: {username}, Password: {password}")
    return jsonify({"message": "Login successful"})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
