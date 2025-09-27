from django.contrib import admin
from .models import EmailVerificationCode, UserProfile


@admin.register(EmailVerificationCode)
class EmailVerificationCodeAdmin(admin.ModelAdmin):
    list_display = ('email', 'code', 'created_at', 'expires_at', 'used')
    search_fields = ('email', 'code')


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'email_verified')
    search_fields = ('user__username',)









