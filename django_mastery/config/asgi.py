"""ASGI এন্ট্রি-পয়েন্ট — async সার্ভার (Uvicorn/Daphne) এবং
WebSocket/Channels ব্যবহার করলে এটা লাগে। সাধারণ sync সাইটে wsgi.py-ই যথেষ্ট।
"""
import os

from django.core.asgi import get_asgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")

application = get_asgi_application()
