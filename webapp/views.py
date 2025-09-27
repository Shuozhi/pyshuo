from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.utils import timezone
from django.views.decorators.http import require_http_methods
from django.db import transaction
from django.contrib.auth.models import User
import re
import random
import string
from datetime import timedelta

from .models import EmailVerificationCode, UserProfile


def is_valid_email(email: str) -> bool:
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None


def index(request):
    return render(request, 'index.html')


@require_http_methods(["POST"])
@transaction.atomic
def register(request):
    data = request.json if hasattr(request, 'json') else None
    if data is None:
        data = request.POST.dict()

    username = data.get('username')
    password = data.get('password')
    email = data.get('email')
    email_code = data.get('email_code')

    if not username or not password:
        return JsonResponse({'success': False, 'message': '用户名和密码不能为空'})

    # 用户名唯一
    if User.objects.filter(username=username).exists():
        return JsonResponse({'success': False, 'message': '用户名已存在'})

    # 邮箱唯一与格式
    if email:
        if User.objects.filter(email=email).exists():
            return JsonResponse({'success': False, 'message': '邮箱已被注册'})
        if not is_valid_email(email):
            return JsonResponse({'success': False, 'message': '邮箱格式不正确'})

        # 校验验证码
        code_record = EmailVerificationCode.objects.filter(
            email=email, code=email_code, used=False
        ).first()
        if not code_record or code_record.expires_at < timezone.now():
            return JsonResponse({'success': False, 'message': '邮箱验证码无效或已过期'})

    user = User.objects.create_user(username=username, password=password, email=email or '')
    UserProfile.objects.create(user=user, email_verified=bool(email))

    if email:
        code_record.used = True
        code_record.save(update_fields=['used'])

    return JsonResponse({'success': True, 'message': '注册成功'})


@require_http_methods(["GET", "POST"])
def login_view(request):
    if request.method == 'GET':
        return render(request, 'login.html')

    data = request.json if hasattr(request, 'json') else None
    if data is None:
        data = request.POST.dict()

    username = data.get('username')
    password = data.get('password')

    user = authenticate(request, username=username, password=password)
    if user is not None:
        login(request, user)
        return JsonResponse({'success': True, 'message': '登录成功', 'redirect': '/dashboard'})
    return JsonResponse({'success': False, 'message': '用户名或密码错误'})


@require_http_methods(["POST"])
@transaction.atomic
def send_email_code_view(request):
    data = request.json if hasattr(request, 'json') else None
    if data is None:
        data = request.POST.dict()

    email = data.get('email')
    if not email:
        return JsonResponse({'success': False, 'message': '邮箱不能为空'})
    if not is_valid_email(email):
        return JsonResponse({'success': False, 'message': '邮箱格式不正确'})
    if User.objects.filter(email=email).exists():
        return JsonResponse({'success': False, 'message': '邮箱已被注册'})

    code = ''.join(random.choices(string.digits, k=6))
    expires_at = timezone.now() + timedelta(minutes=5)
    EmailVerificationCode.objects.create(email=email, code=code, expires_at=expires_at)

    # 模拟发送
    print(f"发送邮件验证码到 {email}: {code}")

    return JsonResponse({'success': True, 'message': '验证码已发送到邮箱'})


def user_status(request):
    if request.user.is_authenticated:
        return JsonResponse({'logged_in': True, 'username': request.user.username})
    return JsonResponse({'logged_in': False, 'username': None})


@login_required
def dashboard(request):
    return render(request, 'dashboard.html', {'user': request.user})


def features(request):
    return render(request, 'features.html', {'user': request.user if request.user.is_authenticated else None})


def about(request):
    return render(request, 'about.html', {'user': request.user if request.user.is_authenticated else None})


def oop(request):
    return render(request, 'oop.html', {'user': request.user if request.user.is_authenticated else None})


def memory(request):
    return render(request, 'memory.html', {'user': request.user if request.user.is_authenticated else None})


@login_required
def logout_view(request):
    logout(request)
    return redirect('/')









