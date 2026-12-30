#!/usr/bin/env python
"""Django-র কমান্ড-লাইন ইউটিলিটি।

python manage.py <command> চালালে এই ফাইলই এন্ট্রি-পয়েন্ট।
যেমন: runserver, migrate, makemigrations, createsuperuser, test, shell, seed_data...
"""
import os
import sys


def main():
    # কোন settings মডিউল ব্যবহার হবে তা এনভায়রনমেন্ট ভেরিয়েবলে সেট করা হয়।
    # Django-র প্রায় সব ম্যাজিক শুরু হয় settings লোড দিয়ে।
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Django import করা যাচ্ছে না — venv অ্যাক্টিভ করেছেন? "
            "pip install -r requirements.txt চালান।"
        ) from exc
    # CLI আর্গুমেন্ট Django-র ম্যানেজমেন্ট সিস্টেমে পাঠিয়ে দেওয়া হয়
    execute_from_command_line(sys.argv)


if __name__ == "__main__":
    main()
