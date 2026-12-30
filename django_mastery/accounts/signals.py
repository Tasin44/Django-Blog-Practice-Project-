"""Signals — "কিছু ঘটলে আমাকে জানাও" ইভেন্ট সিস্টেম।

এখানে: নতুন User সেভ হলেই অটো Profile তৈরি।
রেজিস্ট্রেশন হয় apps.py-র ready() থেকে এই মডিউল import করে।
"""
from django.conf import settings
from django.db.models.signals import post_save
from django.dispatch import receiver

from .models import Profile


@receiver(post_save, sender=settings.AUTH_USER_MODEL)
def create_or_update_profile(sender, instance, created, **kwargs):
    """User টেবিলে INSERT/UPDATE হওয়ার ঠিক পরে Django এই ফাংশন কল করে।

    আর্গুমেন্ট:
      sender   = যে মডেল থেকে সিগনাল এল (User)
      instance = যে অবজেক্ট সেভ হলো
      created  = True মানে নতুন row (INSERT), False মানে আপডেট
    """
    if created:
        # নতুন ইউজার → খালি প্রোফাইল অটো তৈরি।
        # ফলে user.profile কখনো DoesNotExist দেবে না — ভিউতে নিশ্চিন্তে ব্যবহার করা যায়।
        Profile.objects.create(user=instance)
    # ⚠️ মনে রাখুন: queryset.update() বা bulk_create() এই সিগনাল চালায় না —
    # সিগনাল শুধু instance.save() পথে চলে।
