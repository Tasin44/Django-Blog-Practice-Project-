"""Auth ফর্ম — বিল্ট-ইন UserCreationForm এক্সটেন্ড করে ইমেইল যোগ।"""
from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

from .models import Profile


class RegisterForm(UserCreationForm):
    """UserCreationForm-এ username + password1 + password2 আগে থেকেই আছে
    (পাসওয়ার্ড মিলছে কি না, শক্তি যাচাই, হ্যাশিং — সব বিল্ট-ইন)।
    আমরা শুধু email ফিল্ড যোগ করছি।"""

    email = forms.EmailField(required=True, label="ইমেইল")

    class Meta:
        model = User
        fields = ["username", "email", "password1", "password2"]
        # password1/password2 Meta-তে না থাকলেও ফর্মে থাকে (প্যারেন্ট ক্লাস দেয়)

    def save(self, commit=True):
        # প্যারেন্টের save() পাসওয়ার্ড হ্যাশ করে (set_password চালায়) — তাই super কল জরুরি
        user = super().save(commit=False)
        user.email = self.cleaned_data["email"]
        if commit:
            user.save()  # ← এই save-এ post_save signal চলে → Profile অটো তৈরি!
        return user


class ProfileForm(forms.ModelForm):
    """প্রোফাইল এডিটের ফর্ম — OneToOne মডেলের ModelForm।"""

    class Meta:
        model = Profile
        fields = ["bio", "avatar", "website"]
        labels = {"bio": "পরিচিতি", "avatar": "প্রোফাইল ছবি", "website": "ওয়েবসাইট"}
        widgets = {"bio": forms.Textarea(attrs={"rows": 4, "class": "input"})}
