from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

# 初始化数据库
def init_db():
    conn = sqlite3.connect('order.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS orders
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  name TEXT,
                  phone TEXT,
                  line_type TEXT,
                  pound_type TEXT,
                  pound_val TEXT,
                  pay_status TEXT,
                  appoint_time TEXT,
                  remark TEXT,
                  create_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP)''')
    conn.commit()
    conn.close()

init_db()

# 预约首页
@app.route('/')
def index():
    return render_template('index.html')

# 提交预约
@app.route('/submit', methods=['POST'])
def submit():
    data = request.form
    conn = sqlite3.connect('order.db')
    c = conn.cursor()
    c.execute('''INSERT INTO orders
                 (name, phone, line_type, pound_type, pound_val, pay_status, appoint_time, remark)
                 VALUES (?,?,?,?,?,?,?,?)''',
              (data['name'], data['phone'], data['line_type'],
               data['poundType'], data['pound'], data['pay_status'],
               data['reserve_time'], data['remark']))
    conn.commit()
    conn.close()
    return redirect(url_for('admin'))

# 登录页
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        # 默认账号密码，可自行修改
        if username == "admin" and password == "123456":
            return redirect(url_for('admin'))
    return render_template('login.html')

# 后台订单列表
@app.route('/admin')
def admin():
    conn = sqlite3.connect('order.db')
    c = conn.cursor()
    c.execute("SELECT * FROM orders ORDER BY id DESC")
    orders = c.fetchall()
    conn.close()
    return render_template('admin.html', list_data=orders)

# 删除订单
@app.route('/delete/<int:oid>')
def delete(oid):
    conn = sqlite3.connect('order.db')
    c = conn.cursor()
    c.execute("DELETE FROM orders WHERE id=?", (oid,))
    conn.commit()
    conn.close()
    return redirect(url_for('admin'))

if __name__ == '__main__':
    # host="0.0.0.0" 允许局域网所有设备接入
    app.run(host="0.0.0.0", port=5000, debug=True)