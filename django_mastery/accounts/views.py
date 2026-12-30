"""Accounts ভিউ — রেজিস্ট্রেশন (FBV), প্রোফাইল (LoginRequired FBV)।

লগইন/লগআউটের জন্য বিল্ট-ইন LoginView/LogoutView ব্যবহার করেছি (urls.py দেখুন) —
নিজে লজিক লেখার দরকার নেই, Django authenticate()+login() সব করে দেয়।
"""
from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from .forms import ProfileForm, RegisterForm


def register(request):
    """রেজিস্ট্রেশন — স্ট্যান্ডার্ড ফর্ম প্যাটার্ন (GET: খালি ফর্ম, POST: ভ্যালিডেট+সেভ)।"""
    if request.user.is_authenticated:
        return redirect("blog:post_list")  # আগে থেকেই লগইন করা হলে হোমে পাঠাও

    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()       # পাসওয়ার্ড হ্যাশ হয় + signal-এ Profile তৈরি হয়
            login(request, user)     # রেজিস্ট্রেশনের সাথে সাথে সেশন লগইন
            messages.success(request, f"স্বাগতম, {user.username}! অ্যাকাউন্ট তৈরি হয়েছে।")
            return redirect("blog:post_list")
        # ভ্যালিডেশন ফেল → form-এ এরর আছে, নিচে গিয়ে আবার দেখাব
    else:
        form = RegisterForm()

    return render(request, "accounts/register.html", {"form": form})


@login_required  # সেশনে ইউজার না থাকলে LOGIN_URL-এ redirect
def profile(request):
    """নিজের প্রোফাইল দেখা + এডিট — একই পেজে দুই কাজ।"""
    # signal নিশ্চিত করেছে প্রোফাইল আছে; তবু get_or_create প্রতিরক্ষামূলক
    profile_obj = request.user.profile

    if request.method == "POST":
        # instance=profile_obj → ফর্ম ঐ বিদ্যমান row আপডেট করবে (নতুন বানাবে না)
        # request.FILES → ছবি আপলোডের জন্য বাধ্যতামূলক
        form = ProfileForm(request.POST, request.FILES, instance=profile_obj)
        if form.is_valid():
            form.save()
            messages.success(request, "প্রোফাইল আপডেট হয়েছে!")
            return redirect("accounts:profile")  # PRG প্যাটার্ন
    else:
        # instance দিয়ে ফর্ম বাঁধলে ইনপুটগুলো বর্তমান মান দিয়ে ভরাট থাকে
        form = ProfileForm(instance=profile_obj)

    return render(request, "accounts/profile.html", {
        "form": form,
        # reverse FK: user.posts.all() — blog.Post-এর related_name="posts"
        "my_posts": request.user.posts.all(),
    })
