from flask import Flask, render_template, request, jsonify, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, logout_user, login_required, current_user
from werkzeug.security import generate_password_hash, check_password_hash
import re
import random
import string
from datetime import datetime, timedelta

app = Flask(__name__)
# app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql://lsz:123456@localhost:5432/pyshuo'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///site.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = 'your-secret-key-here'  # 用于会话加密

db = SQLAlchemy(app)
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

# 用户模型 - 支持邮箱注册
class User(UserMixin, db.Model):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(64), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=True)
    password = db.Column(db.String(128), nullable=False)
    email_verified = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

# 邮箱验证码模型
class EmailVerificationCode(db.Model):
    __tablename__ = 'email_verification_codes'
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), nullable=False)
    code = db.Column(db.String(6), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    expires_at = db.Column(db.DateTime, nullable=False)
    used = db.Column(db.Boolean, default=False)

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# 验证邮箱格式
def is_valid_email(email):
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

# 生成验证码
def generate_verification_code():
    return ''.join(random.choices(string.digits, k=6))

# 发送邮件验证码（模拟）
def send_email_code(email, code):
    # 这里需要接入真实的邮件服务
    # 例如：SendGrid、Mailgun、阿里云邮件推送等
    print(f"发送邮件验证码到 {email}: {code}")
    return True

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/register', methods=['POST'])
def register():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')
    email = data.get('email')
    email_code = data.get('email_code')
    
    if not username or not password:
        return jsonify({'success': False, 'message': '用户名和密码不能为空'})
    
    try:
        # 检查用户名是否已存在
        if User.query.filter_by(username=username).first():
            return jsonify({'success': False, 'message': '用户名已存在'})
        
        # 检查邮箱是否已存在
        if email and User.query.filter_by(email=email).first():
            return jsonify({'success': False, 'message': '邮箱已被注册'})
        
        # 验证邮箱格式
        if email and not is_valid_email(email):
            return jsonify({'success': False, 'message': '邮箱格式不正确'})
        
        # 验证邮箱验证码
        if email:
            if not email_code:
                return jsonify({'success': False, 'message': '请输入邮箱验证码'})
            
            code_record = EmailVerificationCode.query.filter_by(
                email=email, 
                code=email_code, 
                used=False
            ).first()
            
            if not code_record or code_record.expires_at < datetime.utcnow():
                return jsonify({'success': False, 'message': '邮箱验证码无效或已过期'})
        
        # 创建用户
        hashed_password = generate_password_hash(password)
        user = User(
            username=username, 
            password=hashed_password,
            email=email,
            email_verified=bool(email)
        )
        
        db.session.add(user)
        
        # 标记验证码为已使用
        if email:
            code_record.used = True
        
        db.session.commit()
        return jsonify({'success': True, 'message': '注册成功'})
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'success': False, 'message': '注册失败，请稍后重试'})

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'GET':
        return render_template('login.html')
    
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')
    
    try:
        user = User.query.filter_by(username=username).first()
        if user and check_password_hash(user.password, password):
            login_user(user)
            return jsonify({'success': True, 'message': '登录成功', 'redirect': '/dashboard'})
        else:
            return jsonify({'success': False, 'message': '用户名或密码错误'})
    except Exception as e:
        return jsonify({'success': False, 'message': '登录失败，请稍后重试'})

# 发送邮箱验证码
@app.route('/send_email_code', methods=['POST'])
def send_email_code_route():
    data = request.get_json()
    email = data.get('email')
    
    if not email:
        return jsonify({'success': False, 'message': '邮箱不能为空'})
    
    if not is_valid_email(email):
        return jsonify({'success': False, 'message': '邮箱格式不正确'})
    
    if User.query.filter_by(email=email).first():
        return jsonify({'success': False, 'message': '邮箱已被注册'})
    
    try:
        # 生成验证码
        code = generate_verification_code()
        
        # 保存验证码到数据库
        expires_at = datetime.utcnow() + timedelta(minutes=5)  # 5分钟过期
        code_record = EmailVerificationCode(
            email=email,
            code=code,
            expires_at=expires_at
        )
        
        db.session.add(code_record)
        db.session.commit()
        
        # 发送邮件
        if send_email_code(email, code):
            return jsonify({'success': True, 'message': '验证码已发送到邮箱'})
        else:
            return jsonify({'success': False, 'message': '发送失败，请重试'})
            
    except Exception as e:
        db.session.rollback()
        return jsonify({'success': False, 'message': '发送失败，请稍后重试'})

@app.route('/api/user/status')
def get_user_status():
    if current_user.is_authenticated:
        return jsonify({
            'logged_in': True,
            'username': current_user.username
        })
    else:
        return jsonify({
            'logged_in': False,
            'username': None
        })

@app.route('/dashboard')
@login_required
def dashboard():
    return render_template('dashboard.html', user=current_user)

@app.route('/features')    # 默认Get请求
def features():
    return render_template('features.html', user=current_user if current_user.is_authenticated else None)

@app.route('/about')
def about():
    return render_template('about.html', user=current_user if current_user.is_authenticated else None)

@app.route('/oop')
def oop():
    return render_template('oop.html', user=current_user if current_user.is_authenticated else None)

@app.route('/memory')
def memory():
    return render_template('memory.html', user=current_user if current_user.is_authenticated else None)

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('index'))

if __name__ == '__main__':
    # 初始化数据库（只需第一次用）
    with app.app_context():
        db.create_all()
    app.run(host='0.0.0.0', port=8080, debug=True)
