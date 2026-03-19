import sqlite3
from flask import Flask, render_template, request, session, redirect, url_for

app = Flask(__name__)
app.secret_key = 'zoo_in_gong_secret'

def get_db_connection():
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row  # 데이터를 딕셔너리처럼 쉽게 다루기 위한 설정
    return conn

# 1. 메인 페이지 (index.html)
@app.route('/')
def index():
    # 세션에서 로그인된 유저 ID가 있는지 확인합니다.
    user_id = session.get('user_id')
    # logged_in_user 변수에 유저 ID를 담아 index.html로 보냅니다.
    return render_template('index.html', logged_in_user=user_id)

# 2. 회원가입 페이지 및 처리 (register.html)
@app.route('/register', methods=['GET', 'POST'])
def register():
    # 폼에서 제출(Submit) 버튼을 눌렀을 때 (POST)
    if request.method == 'POST':
        user_id = request.form.get('id')
        user_pw = request.form.get('pw')
        species = request.form.get('species')
        age = request.form.get('age')
        weight = request.form.get('weight')
        neighborhood = request.form.get('neighborhood')

        conn = get_db_connection()
        cursor = conn.cursor()

        # 이미 가입된 아이디가 있는지 DB에서 검색합니다.
        cursor.execute('SELECT id FROM users WHERE id = ?', (user_id,))
        existing_user = cursor.fetchone()

        if existing_user:
            # 중복된 아이디가 있으면 가입 실패 페이지를 보여줍니다.
            conn.close()
            return render_template('register_failure.html')
        else:
            # 중복이 없으면 DB에 모든 정보를 저장합니다.
            cursor.execute('''
                INSERT INTO users (id, pw, species, age, weight, neighborhood)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (user_id, user_pw, species, age, weight, neighborhood))
            
            conn.commit() # 변경사항 저장
            conn.close()
            return render_template('register_success.html')
            
    # 주소창을 통해 직접 접속했을 때 (GET) 빈 회원가입 폼을 보여줍니다.
    return render_template('register.html')

# 3. 로그인 처리
@app.route('/login', methods=['POST'])
def login():
    user_id = request.form.get('id')
    user_pw = request.form.get('pw')

    conn = get_db_connection()
    cursor = conn.cursor()

    # 입력한 아이디와 비밀번호가 일치하는 정보가 DB에 있는지 확인합니다.
    cursor.execute('SELECT * FROM users WHERE id = ? AND pw = ?', (user_id, user_pw))
    user = cursor.fetchone()
    
    conn.close()

    if user:
        # DB에 정보가 있다면 로그인 성공! 세션에 아이디를 저장하고 메인으로 이동합니다.
        session['user_id'] = user_id
        return redirect(url_for('index'))
    else:
        # 정보가 없다면 로그인 실패 페이지를 보여줍니다.
        return render_template('login_failure.html')

# 4. 로그아웃 처리
@app.route('/logout')
def logout():
    # 세션에서 유저 정보를 지우고 메인으로 이동합니다.
    session.pop('user_id', None)
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)