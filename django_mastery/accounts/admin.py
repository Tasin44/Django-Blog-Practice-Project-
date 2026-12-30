"""Profile-কে admin-এ যুক্ত করা।"""
from django.contrib import admin

from .models import Profile


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ["user", "website"]
    search_fields = ["user__username"]  # FK ভেদ করে সার্চ
