from django.contrib import admin
from django.urls import path
from webapp import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index, name='index'),
    path('register', views.register, name='register'),
    path('login', views.login_view, name='login'),
    path('send_email_code', views.send_email_code_view, name='send_email_code'),
    path('api/user/status', views.user_status, name='user_status'),
    path('dashboard', views.dashboard, name='dashboard'),
    path('features', views.features, name='features'),
    path('about', views.about, name='about'),
    path('oop', views.oop, name='oop'),
    path('memory', views.memory, name='memory'),
    path('logout', views.logout_view, name='logout'),
]



