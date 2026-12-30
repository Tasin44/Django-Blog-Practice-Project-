"""WSGI এন্ট্রি-পয়েন্ট — প্রোডাকশনে Gunicorn/uWSGI এই ফাইল ধরে সার্ভ করে।

উদাহরণ: gunicorn config.wsgi:application
runserver শুধু ডেভেলপমেন্টের জন্য; প্রোডাকশনে কখনো ব্যবহার করবেন না।
"""
import os

from django.core.wsgi import get_wsgi_application

# settings মডিউল নির্দেশ করা হয়
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")

# WSGI অ্যাপ্লিকেশন অবজেক্ট — সার্ভার এটাকেই প্রতি রিকোয়েস্টে কল করে
application = get_wsgi_application()
