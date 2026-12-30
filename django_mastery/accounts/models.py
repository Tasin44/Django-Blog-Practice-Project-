"""Profile মডেল — OneToOneField-এর ক্লাসিক উদাহরণ।

বিল্ট-ইন User টেবিল না ছুঁয়ে বাড়তি তথ্য (bio, avatar) পাশের টেবিলে রাখি।
User ↔ Profile = ১-১ সম্পর্ক (DB-তে user_id-তে UNIQUE কনস্ট্রেইন্ট)।
"""
from django.conf import settings
from django.db import models


class Profile(models.Model):
    # OneToOneField = ForeignKey + unique। এক ইউজারের একটাই প্রোফাইল।
    # related_name="profile" → user.profile দিয়ে সরাসরি অবজেক্ট (ম্যানেজার না!)
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,  # ইউজার মুছলে প্রোফাইলও মুছবে
        related_name="profile",
    )
    bio = models.TextField(blank=True, verbose_name="পরিচিতি")  # blank=True → ফর্মে খালি রাখা অনুমোদিত
    avatar = models.ImageField(upload_to="avatars/", blank=True, verbose_name="ছবি")
    website = models.URLField(blank=True)  # URL ভ্যালিডেশনসহ CharField

    def __str__(self):
        return f"{self.user.username}-এর প্রোফাইল"
