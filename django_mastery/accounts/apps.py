"""AccountsConfig — এখানে ready() হুকে signal কানেক্ট করা হয়।"""
from django.apps import AppConfig


class AccountsConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "accounts"
    verbose_name = "অ্যাকাউন্ট"

    def ready(self):
        # ready() Django স্টার্টআপে একবার চলে।
        # signals মডিউল import করলেই ভেতরের @receiver ডেকোরেটরগুলো রেজিস্টার হয়ে যায়।
        # ⚠️ মডেল import এখানে করবেন না — app registry তখনো পুরোপুরি রেডি নাও থাকতে পারে;
        # signals.py-র ভেতরে import করাই নিরাপদ।
        from . import signals  # noqa: F401
