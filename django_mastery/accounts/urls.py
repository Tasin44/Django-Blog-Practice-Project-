"""accounts URLconf — /accounts/ প্রিফিক্সের নিচে (config/urls.py-র include)।"""
from django.contrib.auth import views as auth_views
from django.urls import path

from . import views

app_name = "accounts"

urlpatterns = [
    path("register/", views.register, name="register"),

    # বিল্ট-ইন LoginView: GET → ফর্ম দেখায়, POST → authenticate() করে সেশন খোলে।
    # শুধু টেমপ্লেটের পাথ বলে দিলেই হয়! সফল হলে settings.LOGIN_REDIRECT_URL-এ যায়।
    path("login/", auth_views.LoginView.as_view(template_name="accounts/login.html"), name="login"),

    # LogoutView (Django 5+): POST ছাড়া লগআউট করে না (CSRF সুরক্ষা) —
    # তাই টেমপ্লেটে লগআউট "লিংক" না, ছোট ফর্মের বাটন।
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),

    path("profile/", views.profile, name="profile"),
]
