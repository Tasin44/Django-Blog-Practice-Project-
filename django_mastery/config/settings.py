"""Django settings — পুরো প্রজেক্টের কনফিগারেশন এক জায়গায়।

Django চালু হওয়ার সময় সবার আগে এই ফাইল লোড হয়।
কোন app সক্রিয়, কোন ডেটাবেজ, টেমপ্লেট কোথায়, কোন middleware — সব এখানে।
"""
from pathlib import Path

# BASE_DIR = প্রজেক্টের রুট ফোল্ডার (যেখানে manage.py আছে)।
# settings.py → config/ → রুট; তাই .parent.parent
BASE_DIR = Path(__file__).resolve().parent.parent

# ─────────────────────────────────────────────────────────────
# নিরাপত্তা সেটিংস
# ─────────────────────────────────────────────────────────────

# SECRET_KEY: সেশন/CSRF টোকেন/পাসওয়ার্ড-রিসেট টোকেন সাইন করতে ব্যবহৃত।
# প্রোডাকশনে এনভায়রনমেন্ট ভেরিয়েবল থেকে আনুন, কখনো git-এ কমিট করবেন না।
SECRET_KEY = "django-insecure-learning-project-only-change-me-in-production"

# DEBUG=True: এরর হলে বিস্তারিত ডিবাগ পেজ দেখায় + static/media নিজে সার্ভ করে।
# প্রোডাকশনে অবশ্যই False — নাহলে কোড/সেটিংস ফাঁস হয়ে যায়!
DEBUG = True

# কোন হোস্টনেম থেকে এই সাইট সার্ভ করা অনুমোদিত। DEBUG=False হলে বাধ্যতামূলক।
ALLOWED_HOSTS = []

# ─────────────────────────────────────────────────────────────
# অ্যাপ্লিকেশন রেজিস্ট্রি
# ─────────────────────────────────────────────────────────────
# এখানে নাম না থাকলে Django ঐ app-এর মডেল/টেমপ্লেট/কমান্ড কিছুই খুঁজে পায় না।
INSTALLED_APPS = [
    "django.contrib.admin",         # বিল্ট-ইন অ্যাডমিন প্যানেল (/admin/)
    "django.contrib.auth",          # ইউজার, গ্রুপ, পারমিশন, পাসওয়ার্ড হ্যাশিং
    "django.contrib.contenttypes",  # মডেলের মেটাডেটা ট্র্যাক করে (admin/auth-এর ভিত্তি)
    "django.contrib.sessions",      # সেশন সিস্টেম (লগইন মনে রাখা)
    "django.contrib.messages",      # flash মেসেজ (একবার দেখিয়ে উধাও)
    "django.contrib.staticfiles",   # CSS/JS সংগ্রহ ও সার্ভিং

    # আমাদের নিজের app দুটি:
    "blog.apps.BlogConfig",         # AppConfig ক্লাস ধরে রেজিস্টার (ready() হুক কাজ করে)
    "accounts.apps.AccountsConfig",
]

# ─────────────────────────────────────────────────────────────
# Middleware — প্রতিটি request/response যেসব স্তর ভেদ করে
# ─────────────────────────────────────────────────────────────
# ক্রম গুরুত্বপূর্ণ: request উপর→নিচে, response নিচে→উপরে যায়।
MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",          # সিকিউরিটি হেডার (HSTS ইত্যাদি)
    "django.contrib.sessions.middleware.SessionMiddleware",   # request.session চালু করে
    "django.middleware.common.CommonMiddleware",              # URL normalization (APPEND_SLASH)
    "django.middleware.csrf.CsrfViewMiddleware",              # POST-এ CSRF টোকেন যাচাই
    "django.contrib.auth.middleware.AuthenticationMiddleware",# request.user সেট করে (session থেকে)
    "django.contrib.messages.middleware.MessageMiddleware",   # flash মেসেজ স্টোরেজ
    "django.middleware.clickjacking.XFrameOptionsMiddleware", # iframe clickjacking প্রতিরোধ
    "blog.middleware.RequestTimingMiddleware",                # আমাদের কাস্টম: প্রতি রিকোয়েস্টের সময় মাপে
]

# কোন urls.py মূল রুট URLconf হবে
ROOT_URLCONF = "config.urls"

# ─────────────────────────────────────────────────────────────
# টেমপ্লেট ইঞ্জিন
# ─────────────────────────────────────────────────────────────
TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",  # DTL ইঞ্জিন
        "DIRS": [BASE_DIR / "templates"],  # গ্লোবাল টেমপ্লেট ফোল্ডার (base.html এখানে)
        "APP_DIRS": True,                  # প্রতিটি app-এর templates/ ফোল্ডারও খোঁজা হবে
        "OPTIONS": {
            # context processor = প্রতিটি টেমপ্লেটে অটো-ইনজেক্ট হওয়া ভেরিয়েবল
            "context_processors": [
                "django.template.context_processors.request",   # {{ request }}
                "django.contrib.auth.context_processors.auth",  # {{ user }}, {{ perms }}
                "django.contrib.messages.context_processors.messages",  # {{ messages }}
                "blog.context_processors.site_info",            # আমাদের: {{ SITE_NAME }} ইত্যাদি
            ],
        },
    },
]

# WSGI সার্ভার কোন অ্যাপ্লিকেশন ব্যবহার করবে
WSGI_APPLICATION = "config.wsgi.application"

# ─────────────────────────────────────────────────────────────
# ডেটাবেজ
# ─────────────────────────────────────────────────────────────
# ডেভেলপমেন্টে SQLite (ফাইল-ভিত্তিক, শূন্য কনফিগ)।
# প্রোডাকশনে PostgreSQL সুপারিশ: ENGINE="django.db.backends.postgresql" + NAME/USER/PASSWORD/HOST/PORT
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    }
}

# ─────────────────────────────────────────────────────────────
# পাসওয়ার্ড ভ্যালিডেশন — createsuperuser/register-এ এই নিয়মগুলো চেক হয়
# ─────────────────────────────────────────────────────────────
AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},  # username-এর মতো পাসওয়ার্ড না
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},            # ন্যূনতম ৮ অক্ষর
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},           # "password123" টাইপ না
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},          # শুধু সংখ্যা না
]

# ─────────────────────────────────────────────────────────────
# ভাষা ও সময়
# ─────────────────────────────────────────────────────────────
LANGUAGE_CODE = "bn"        # ইন্টারফেস/ফর্ম এরর বাংলায় দেখাবে (Django-র bn অনুবাদ আছে)
TIME_ZONE = "Asia/Dhaka"    # লোকাল টাইমজোন
USE_I18N = True             # অনুবাদ সিস্টেম চালু
USE_TZ = True               # DB-তে UTC-তে সেভ, দেখানোর সময় লোকাল জোনে রূপান্তর (বেস্ট প্র্যাকটিস)

# ─────────────────────────────────────────────────────────────
# Static (CSS/JS — ডেভেলপারের ফাইল) ও Media (ইউজার আপলোড)
# ─────────────────────────────────────────────────────────────
STATIC_URL = "static/"                       # ব্রাউজারে URL প্রিফিক্স: /static/css/style.css
STATICFILES_DIRS = [BASE_DIR / "static"]     # গ্লোবাল static ফোল্ডার
STATIC_ROOT = BASE_DIR / "staticfiles"       # collectstatic প্রোডাকশনের জন্য এখানে জমা করবে

MEDIA_URL = "media/"                         # আপলোড ফাইলের URL প্রিফিক্স
MEDIA_ROOT = BASE_DIR / "media"              # আপলোড ফাইল ডিস্কে এখানে সেভ হয়

# নতুন AutoField-এর ডিফল্ট টাইপ (৬৪-বিট PK) — warning এড়াতে
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

# ─────────────────────────────────────────────────────────────
# Auth রিডাইরেক্ট সেটিংস
# ─────────────────────────────────────────────────────────────
LOGIN_URL = "accounts:login"             # @login_required / LoginRequiredMixin এখানে পাঠায়
LOGIN_REDIRECT_URL = "blog:post_list"    # সফল লগইনের পর কোথায় যাবে
LOGOUT_REDIRECT_URL = "blog:post_list"   # লগআউটের পর কোথায় যাবে

# ─────────────────────────────────────────────────────────────
# Email — ডেভেলে কনসোলে প্রিন্ট হয় (আসল SMTP লাগে না)
# ─────────────────────────────────────────────────────────────
EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"
