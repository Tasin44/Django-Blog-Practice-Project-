"""Accounts টেস্ট — রেজিস্ট্রেশন ফ্লো ও signal যাচাই।"""
from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import Profile


class AuthFlowTests(TestCase):
    def test_register_creates_user_and_profile(self):
        response = self.client.post(reverse("accounts:register"), {
            "username": "newuser",
            "email": "new@example.com",
            "password1": "StrongPass!9x",
            "password2": "StrongPass!9x",
        })
        self.assertEqual(response.status_code, 302)  # সফল → redirect
        user = User.objects.get(username="newuser")
        # post_save signal ঠিকমতো Profile বানিয়েছে কি না — এটাই signal-এর টেস্ট
        self.assertTrue(Profile.objects.filter(user=user).exists())
        # পাসওয়ার্ড plain-text সেভ হয়নি (হ্যাশ যাচাই)
        self.assertNotEqual(user.password, "StrongPass!9x")
        self.assertTrue(user.check_password("StrongPass!9x"))

    def test_profile_requires_login(self):
        response = self.client.get(reverse("accounts:profile"))
        self.assertEqual(response.status_code, 302)  # লগইন পেজে redirect
