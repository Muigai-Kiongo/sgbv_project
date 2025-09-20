from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser 

@admin.register(CustomUser )
class CustomUser (UserAdmin):
    list_display = ('username', 'email', 'is_staff', 'is_anonymous_reporter')
    list_filter = ('is_staff', 'is_anonymous_reporter')
