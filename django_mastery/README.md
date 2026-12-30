# 🐍 Django মাস্টারি গাইড — স্ক্র্যাচ থেকে অ্যাডভান্সড (বাংলা)

> আপনি যেহেতু DRF ডেভেলপার, তাই এই গাইডে বার বার **DRF-এর সাথে তুলনা** করা হয়েছে —
> যাতে আপনার আগের জ্ঞান দিয়েই Django দ্রুত মনে পড়ে যায়।
>
> এই ফোল্ডারে একটি সম্পূর্ণ runnable প্রজেক্টও আছে (`config` + `blog` + `accounts` app)।
> প্রতিটি ফাইলে লাইনে লাইনে বাংলা কমেন্ট দেওয়া আছে।

---

## 📑 সূচিপত্র (Table of Contents)

1. [Django কী? MVT আর্কিটেকচার](#১-django-কী-mvt-আর্কিটেকচার)
2. [DRF বনাম Django — মূল পার্থক্য](#২-drf-বনাম-django--মূল-পার্থক্য)
3. [ইনস্টলেশন ও প্রজেক্ট তৈরি](#৩-ইনস্টলেশন-ও-প্রজেক্ট-তৈরি)
4. [প্রজেক্ট স্ট্রাকচার ও settings.py](#৪-প্রজেক্ট-স্ট্রাকচার-ও-settingspy)
5. [URL Routing (urls.py)](#৫-url-routing-urlspy)
6. [Models ও ফিল্ড টাইপ](#৬-models-ও-ফিল্ড-টাইপ)
7. [Migrations](#৭-migrations)
8. [ORM ও QuerySet API (সম্পূর্ণ)](#৮-orm-ও-queryset-api-সম্পূর্ণ)
9. [Views — Function Based View (FBV)](#৯-views--function-based-view-fbv)
10. [Views — Class Based View (CBV) ও Generic Views](#১০-views--class-based-view-cbv-ও-generic-views)
11. [Templates ও Django Template Language (DTL)](#১১-templates-ও-django-template-language-dtl)
12. [Template Inheritance ও include](#১২-template-inheritance-ও-include)
13. [Forms ও ModelForm](#১৩-forms-ও-modelform)
14. [Admin Panel কাস্টমাইজেশন](#১৪-admin-panel-কাস্টমাইজেশন)
15. [Authentication ও Authorization](#১৫-authentication-ও-authorization)
16. [Sessions ও Cookies](#১৬-sessions-ও-cookies)
17. [Static ও Media Files](#১৭-static-ও-media-files)
18. [Middleware](#১৮-middleware)
19. [Signals](#১৯-signals)
20. [Context Processors](#২০-context-processors)
21. [Custom Template Tags ও Filters](#২১-custom-template-tags-ও-filters)
22. [Management Commands](#২২-management-commands)
23. [ORM অ্যাডভান্সড: Optimization, Aggregation, Transactions](#২৩-orm-অ্যাডভান্সড-optimization-aggregation-transactions)
24. [Caching](#২৪-caching)
25. [Testing](#২৫-testing)
26. [Security](#২৬-security)
27. [Email, Pagination, Messages, i18n](#২৭-email-pagination-messages-i18n)
28. [Deployment](#২৮-deployment)
29. [এই প্রজেক্ট রান করার নিয়ম](#২৯-এই-প্রজেক্ট-রান-করার-নিয়ম)
30. [প্রজেক্ট ফাইল ম্যাপ — কোন ফাইলে কী শিখবেন](#৩০-প্রজেক্ট-ফাইল-ম্যাপ--কোন-ফাইলে-কী-শিখবেন)

---

## ১. Django কী? MVT আর্কিটেকচার

Django হলো Python-এর একটি **"batteries-included" full-stack web framework**।
ORM, Admin panel, Auth, Forms, Templating — সব বিল্ট-ইন। DRF আসলে Django-র উপরেই বসানো একটি লাইব্রেরি।

Django-র প্যাটার্নের নাম **MVT (Model–View–Template)**:

```
ব্রাউজার ──HTTP Request──▶ URLconf (urls.py) ──▶ View (views.py)
                                                   │
                                     ┌─────────────┼─────────────┐
                                     ▼             ▼             ▼
                                 Model          Form         অন্যান্য লজিক
                              (models.py)    (forms.py)
                                     │
                                     ▼
                              Template (HTML) ──▶ HTTP Response ──▶ ব্রাউজার
```

| MVT অংশ | কাজ | MVC-তে সমতুল্য | DRF-তে আপনি যা লেখেন |
|---|---|---|---|
| **Model** | ডেটাবেজ টেবিল + বিজনেস ডেটা লজিক | Model | একই `models.py` |
| **View** | রিকোয়েস্ট নিয়ে কী হবে ঠিক করে | Controller | `views.py` (কিন্তু Response-এর বদলে HTML render করে) |
| **Template** | HTML প্রেজেন্টেশন | View | নেই — DRF JSON ফেরত দেয়, ফ্রন্টএন্ড আলাদা |

> 💡 **DRF ডেভেলপারদের জন্য মূল মানসিক পরিবর্তন:**
> `Response(serializer.data)` → `render(request, "x.html", context)`
> Serializer-এর ভ্যালিডেশন → **Form**-এর ভ্যালিডেশন
> Router → হাতে লেখা `urlpatterns`

---

## ২. DRF বনাম Django — মূল পার্থক্য

| বিষয় | DRF (আপনি যা জানেন) | Plain Django (এখন যা লাগবে) |
|---|---|---|
| রেসপন্স | `Response(data)` → JSON | `render(request, template, ctx)` → HTML |
| ভ্যালিডেশন | `Serializer.is_valid()` | `Form.is_valid()` |
| ইনপুট ডেটা | `request.data` (JSON+form) | `request.POST` / `request.GET` / `request.FILES` |
| URL | `router.register(...)` | `path("posts/<int:pk>/", view)` |
| Auth | Token / JWT | **Session-based** (cookie) |
| Permission | `permission_classes` | `LoginRequiredMixin`, `@login_required`, `UserPassesTestMixin` |
| Generic views | `ListAPIView`, `CreateAPIView` | `ListView`, `CreateView` (নাম প্রায় একই!) |
| Pagination | `PageNumberPagination` | `Paginator` ক্লাস / CBV-তে `paginate_by` |
| টেস্টিং | `APIClient` | `self.client` (Django test Client) |

DRF-এর `APIView` আসলে Django-র `View` ক্লাসেরই এক্সটেনশন — তাই ভিত্তিটা একই।

---

## ৩. ইনস্টলেশন ও প্রজেক্ট তৈরি

```bash
# ১) ভারচুয়াল এনভায়রনমেন্ট — প্রতিটি প্রজেক্টের ডিপেন্ডেন্সি আলাদা রাখতে
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# ২) Django ইনস্টল
pip install django pillow       # Pillow লাগে ImageField ব্যবহার করলে

# ৩) প্রজেক্ট তৈরি — "config" হলো প্রজেক্ট প্যাকেজের নাম (আমরা mysite-এর বদলে config রাখি, এটা প্রচলিত কনভেনশন)
django-admin startproject config .
# শেষের "." মানে কারেন্ট ডিরেক্টরিতেই তৈরি হবে — বাড়তি নেস্টেড ফোল্ডার হবে না

# ৪) app তৈরি — এক প্রজেক্টে অনেক app থাকতে পারে (প্রতিটি app = একটি ফিচার মডিউল)
python manage.py startapp blog
python manage.py startapp accounts

# ৫) ডেটাবেজ টেবিল তৈরি (built-in auth/admin/session টেবিলসহ)
python manage.py migrate

# ৬) অ্যাডমিন ইউজার তৈরি
python manage.py createsuperuser

# ৭) ডেভেলপমেন্ট সার্ভার চালু
python manage.py runserver      # http://127.0.0.1:8000
```

> ⚠️ **Project vs App:** Project = পুরো সাইট (settings, root urls)।
> App = প্লাগেবল ফিচার (blog, accounts, shop...)। এক app অন্য প্রজেক্টেও reuse করা যায়।
> নতুন app বানালেই হবে না — `settings.py`-র `INSTALLED_APPS`-এ রেজিস্টার করতে হয়।

---

## ৪. প্রজেক্ট স্ট্রাকচার ও settings.py

```
django_mastery/
├── manage.py              # CLI এন্ট্রি-পয়েন্ট (migrate, runserver, shell...)
├── config/                # প্রজেক্ট প্যাকেজ
│   ├── settings.py        # সব কনফিগারেশন
│   ├── urls.py            # Root URLconf — সব URL-এর প্রবেশদ্বার
│   ├── wsgi.py            # প্রোডাকশন সার্ভার (Gunicorn/uWSGI) এন্ট্রি
│   └── asgi.py            # Async সার্ভার (Daphne/Uvicorn) এন্ট্রি
├── blog/                  # আমাদের মূল app
├── accounts/              # auth/profile app
├── templates/             # গ্লোবাল HTML টেমপ্লেট
├── static/                # CSS/JS/ছবি (ডেভেলপারের দেওয়া)
└── media/                 # ইউজারের আপলোড করা ফাইল
```

`settings.py`-র গুরুত্বপূর্ণ অংশ (এই প্রজেক্টের `config/settings.py`-তে পূর্ণ কমেন্টসহ আছে):

```python
INSTALLED_APPS = [
    # Django-র বিল্ট-ইন app গুলো:
    "django.contrib.admin",        # অ্যাডমিন প্যানেল
    "django.contrib.auth",         # ইউজার/গ্রুপ/পারমিশন সিস্টেম
    "django.contrib.contenttypes", # generic relation-এর জন্য (admin/auth নির্ভর করে)
    "django.contrib.sessions",     # সেশন সিস্টেম
    "django.contrib.messages",     # এক-বার-দেখানো ফ্ল্যাশ মেসেজ
    "django.contrib.staticfiles",  # static ফাইল হ্যান্ডলিং
    # আমাদের app গুলো:
    "blog",
    "accounts",
]

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",  # ডেভেলপমেন্টে sqlite যথেষ্ট
        "NAME": BASE_DIR / "db.sqlite3",
        # প্রোডাকশনে PostgreSQL:
        # "ENGINE": "django.db.backends.postgresql",
        # "NAME": "mydb", "USER": "...", "PASSWORD": "...", "HOST": "localhost",
    }
}

TEMPLATES = [{
    "BACKEND": "django.template.backends.django.DjangoTemplates",
    "DIRS": [BASE_DIR / "templates"],   # গ্লোবাল টেমপ্লেট ফোল্ডার
    "APP_DIRS": True,                   # প্রতিটি app-এর templates/ ফোল্ডারও খুঁজবে
    "OPTIONS": {"context_processors": [
        # এগুলো প্রতিটি টেমপ্লেটে অটো ভেরিয়েবল পাঠায় (request, user, messages...)
        "django.template.context_processors.request",
        "django.contrib.auth.context_processors.auth",   # {{ user }} পাওয়া যায় এজন্যই
        "django.contrib.messages.context_processors.messages",
    ]},
}]
```

অন্যান্য দরকারি সেটিংস: `DEBUG`, `ALLOWED_HOSTS`, `SECRET_KEY`, `LANGUAGE_CODE`,
`TIME_ZONE`, `STATIC_URL`, `MEDIA_ROOT`, `LOGIN_URL`, `LOGIN_REDIRECT_URL`, `LOGOUT_REDIRECT_URL`।

---

## ৫. URL Routing (urls.py)

DRF-এর router-এর বদলে এখানে URL প্যাটার্ন হাতে লিখতে হয়:

```python
# config/urls.py — Root URLconf
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),          # /admin/ → বিল্ট-ইন অ্যাডমিন
    path("", include("blog.urls")),           # বাকি সব → blog app-এর urls.py-তে পাঠাও
    path("accounts/", include("accounts.urls")),  # /accounts/... → accounts app
]
```

```python
# blog/urls.py — app-এর নিজের URLconf
from django.urls import path
from . import views

app_name = "blog"   # namespace — টেমপ্লেটে {% url 'blog:post_detail' slug %} লেখা যায়

urlpatterns = [
    # path(রুট, ভিউ, নাম) — নাম দিলে টেমপ্লেট/কোড থেকে reverse করা যায় (হার্ডকোড URL এড়ানো)
    path("", views.post_list, name="post_list"),

    # Path converter: <slug:slug> মানে URL-এর ঐ অংশ slug ভেরিয়েবল হয়ে ভিউতে যাবে
    path("post/<slug:slug>/", views.PostDetailView.as_view(), name="post_detail"),
    # CBV হলে .as_view() লাগে — DRF-এর মতোই

    path("new/", views.PostCreateView.as_view(), name="post_create"),
    path("post/<slug:slug>/edit/", views.PostUpdateView.as_view(), name="post_update"),
]
```




### Slug কী এবং কেন ব্যবহার করি?

ধরো, তোমার একটা blog website আছে। সেখানে তিনটি পোস্ট আছে:
- Learn Django
- Python Basics
- JavaScript Tutorial

প্রতিটি পোস্টের আলাদা URL দরকার।

সাধারণভাবে এমন হতে পারে:
```text
blog.com/post/1/
blog.com/post/2/
blog.com/post/3/
```

কিন্তু slug ব্যবহার করলে:
```text
blog.com/post/learn-django/
blog.com/post/python-basics/
blog.com/post/javascript-tutorial/
```

এখানে `learn-django` হলো slug।

সহজ কথায়: **Slug হলো কোনো পোস্ট বা কনটেন্টকে URL-এর মাধ্যমে চেনার জন্য ব্যবহার করা readable, unique text identifier।**

| অংশ | মানে |
| --- | --- |
| `slug:` (প্রথম) | path converter — Django বলছে "এই অংশে শুধু slug ফরম্যাট আসবে" (`a-z`, `0-9`, `-`, `_`) |
| `slug` (দ্বিতীয়) | variable name — এই মানটা ভিউতে `slug` নামে পাস হবে |

**কার্যপ্রণালী:**
- ইউজার ব্রাউজারে যায়: `/post/my-first-post/`
- Django মেলায়: `<slug:slug>` প্যাটার্নের সাথে `my-first-post` মিলে? হ্যাঁ ✓
- ভিউতে পাঠায়: `PostDetailView(request, slug="my-first-post")`
- ভিউ ভেতরে করে: `Post.objects.get(slug=slug)` → সেই পোস্ট বের করে

**মডেলে slug ফিল্ড লাগে:**
```python
class Post(models.Model):
    title = models.CharField(max_length=200)
    slug  = models.SlugField(unique=True)  # এটা ছাড়া slug URL কাজ করবে না
```

যখন কেউ এই URL ভিজিট করবে:
```text
/post/learn-django/
```

তখন Django ভিউতে পাঠাবে:
```python
slug = "learn-django"
```

তোমার view-তে এভাবে ব্যবহার করতে পারবে:
```python
class PostDetailView(DetailView):
    model = Post
    slug_field = "slug"
    slug_url_kwarg = "slug"
```

Django এই slug দিয়ে database থেকে নির্দিষ্ট পোস্ট খুঁজে বের করবে।

**সবসময় কি slug ব্যবহার করা জরুরি?**

না, সবসময় জরুরি না।

| পরিস্থিতি | কী ব্যবহার করবেন? | কেন? |
| --- | --- | --- |
| ব্লগ, আর্টিকেল, প্রোডাক্ট পেজ | Slug | SEO + সুন্দর URL |
| অ্যাডমিন প্যানেল, ইন্টারনাল টুল | ID (pk) | সহজ ও দ্রুত |
| ইউজার প্রোফাইল | Username বা Slug | পছন্দ অনুসারে |
| API এন্ডপয়েন্ট | সাধারণত ID | সহজ ও নির্ভরযোগ্য |

অর্থাৎ, পাবলিক কনটেন্ট (ব্লগ, নিউজ, প্রোডাক্ট) এর জন্য slug ভালো। শুধু সিস্টেমের ভিতরের কাজের জন্য ID দিলেই চলে।

---

### কেন URL-এ `name` জরুরি? (Why `name` is necessary on the URL)

`name` হলো URL-এর ডাকনাম।

**কখন ব্যবহার করবে:** যখনই code-এর অন্য কোথাও থেকে ওই URL-এ link বা redirect করতে হবে।

`slug` কাজ করে URL-এর ভেতরে (কোন পোস্ট?)। `name` কাজ করে তোমার code-এর ভেতরে (কোন URL?)। User `name` কখনো দেখে না।

**কেন দরকার?**

`name` ছাড়া (hardcode):
```html
<a href="/new/">New Post</a>
```

`name` দিয়ে:
```html
<a href="{% url 'post_create' %}">New Post</a>
```

পরে যদি `"new/"` বদলে `"post/create/"` করো:
- Hardcode করলে ১০টা file-এ গিয়ে ১০ বার বদলাতে হবে।
- `name` ব্যবহার করলে শুধু `urls.py`-তে একবার বদলালেই হবে।

**তোমার code-এ:**
```python
path("new/", views.PostCreateView.as_view(), name="post_create"),
path("post/<slug:slug>/edit/", views.PostUpdateView.as_view(), name="post_update"),
```

**Template-এ:**
```html
<a href="{% url 'post_create' %}">নতুন পোস্ট</a>

<!-- এই URL-এ slug আছে, তাই slug দিতে হবে -->
<a href="{% url 'post_update' slug=post.slug %}">Edit</a>
```

`post.slug` যদি `learn-django` হয়, Django বানাবে `/post/learn-django/edit/`।

**View-তে:**
```python
from django.shortcuts import redirect
from django.urls import reverse_lazy

# function view-এর ভেতরে
return redirect("post_update", slug=post.slug)

# class-based view-তে
success_url = reverse_lazy("post_create")
```

`urls.py`-তে যদি `app_name = "blog"` থাকে, তাহলে লিখতে হবে `'blog:post_update'`।

**এক লাইনে মনে রাখো:** Path বদলাতে পারে, `name` একই থাকে। তাই code-এ সবসময় `name` ধরে ডাকবে।

#### 1. Name ছাড়া (Hardcoded URL):
```html
<a href="/new/">New Post</a>
```
নিজেকেই পুরো URL লিখতে হবে।

#### 2. Name দিয়ে (Dynamic URL):
```python
path("new/", views.PostCreateView.as_view(), name="post_create")
```
```html
<a href="{% url 'post_create' %}">New Post</a>
```
Django `name="post_create"` খুঁজে সঠিক URL তৈরি করবে।

**মূল সুবিধা:** ভবিষ্যতে URL `/new/` থেকে `/create-post/` করলেও HTML পরিবর্তন করতে হবে না। শুধু `urls.py` পরিবর্তন করলেই হবে।

**`urls.py`-র pattern-টা একটা ফাঁকা ঘরওয়ালা ফর্ম:**
```text
post/<slug:slug>/edit/
     └── ফাঁকা ঘর ──┘
```
`post/` আর `/edit/` সবসময় একই থাকে। শুধু মাঝের ঘরটা বদলায়।

তুমি যখন লেখো:
```html
{% url 'post_update' slug=post.slug %}
```
তখন Django-কে আসলে বলছো:
- `'post_update'`: এই নামের ফর্মটা খুঁজে আনো।
- `slug=post.slug`: ফাঁকা ঘরে এই পোস্টের slug বসাও।

```text
ফর্ম:    post/ [  ______  ] /edit/
বসাও:              learn-django
ফলাফল:  /post/learn-django/edit/
```

**একই লাইন, আলাদা পোস্ট, আলাদা URL:**

| `post.slug` | তৈরি হওয়া URL |
| --- | --- |
| `learn-django` | `/post/learn-django/edit/` |
| `python-basics` | `/post/python-basics/edit/` |

**উল্টো দিকটাও মনে রাখো:**
- Link বানানোর সময়: slug → URL-এ বসে।
- User link-এ click করলে: URL থেকে slug বের হয়ে view-তে যায়, আর view সেই পোস্টটা খুঁজে আনে।

**বিল্ট-ইন path converters:** `str` (ডিফল্ট, `/` ছাড়া), `int`, `slug`, `uuid`, `path` (`/` সহ)।

```python
# Regex দরকার হলে re_path:
from django.urls import re_path
re_path(r"^archive/(?P<year>[0-9]{4})/$", views.archive, name="archive")
```

**কাস্টম path converter** (এই প্রজেক্টে `blog/converters.py`-তে আছে):
বিল্ট-ইন `slug` converter শুধু ASCII ম্যাচ করে — বাংলা slug-এর জন্য নিজের converter:

```python
# blog/converters.py
class UnicodeSlugConverter:
    regex = r"[-\w]+"        # \w Unicode-aware: বাংলা অক্ষরও ম্যাচ করে
    def to_python(self, value): return value   # URL → ভিউ আর্গুমেন্ট
    def to_url(self, value): return value      # reverse() → URL

# blog/urls.py — রেজিস্টার করে ব্যবহার:
from django.urls import register_converter
register_converter(UnicodeSlugConverter, "uslug")
path("post/<uslug:slug>/", views.PostDetailView.as_view(), name="post_detail")
```

**URL reverse করা (খুব গুরুত্বপূর্ণ):**

```python
from django.urls import reverse
reverse("blog:post_detail", kwargs={"slug": "my-post"})  # → "/post/my-post/"

# টেমপ্লেটে: {% url 'blog:post_detail' post.slug %}
# মডেলে: get_absolute_url() মেথড (নিচে Models সেকশনে)
```

---

## ৬. Models ও ফিল্ড টাইপ

Model = Python ক্লাস = ডেটাবেজ টেবিল। DRF-তেও যেটা লিখতেন, একদম একই।

```python
from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse

class Category(models.Model):
    name = models.CharField(max_length=100)          # VARCHAR(100)
    slug = models.SlugField(unique=True)             # URL-বান্ধব টেক্সট, unique index

    class Meta:
        verbose_name_plural = "categories"           # admin-এ "Categorys" না দেখিয়ে "categories"

    def __str__(self):
        return self.name                             # admin/shell-এ অবজেক্টের নাম দেখায়

class Post(models.Model):
    # choices — enum-এর মতো; DB-তে ছোট কোড সেভ হয়, ফর্মে dropdown হয়
    class Status(models.TextChoices):
        DRAFT = "draft", "খসড়া"
        PUBLISHED = "published", "প্রকাশিত"

    # সম্পর্ক (Relations):
    author = models.ForeignKey(                      # Many-to-One: অনেক পোস্ট → এক ইউজার
        User, on_delete=models.CASCADE,              # ইউজার মুছলে তার পোস্টও মুছবে
        related_name="posts",                        # উল্টো দিক: user.posts.all()
    )
    category = models.ForeignKey(
        Category, on_delete=models.SET_NULL,         # ক্যাটাগরি মুছলে পোস্ট থাকবে, FK null হবে
        null=True, blank=True, related_name="posts",
    )
    tags = models.ManyToManyField("Tag", blank=True) # Many-to-Many: মাঝে join টেবিল অটো তৈরি হয়
    '''
    আলাদা PostTag টেবিলটা তোমাকে আর হাতে লিখতে হয় না, Django ভেতরে ভেতরে নিজেই সেই join table-টা বানিয়ে দেয়। ফলে একটা পোস্টে যত খুশি তত ট্যাগ দেওয়া যায়।

    -সরাসরি Post মডেলে ForeignKey দিলে কী হবে?

        tags = models.ForeignKey("Tag", on_delete=models.SET_NULL, null=True)

    এটা হলো One-to-Many। এর মানে একটা পোস্টে শুধু একটা ট্যাগই দেওয়া যাবে (যেমন: python অথবা django, দুইটা একসাথে না)। যেমনটা সাধারণত Category বা Author-এর ক্ষেত্রে ব্যবহার করা হয়।

    -নিজে আলাদা টেবিল (join table) বানালে:


        class PostTag(models.Model):
            post = models.ForeignKey(Post, on_delete=models.CASCADE)
            tag = models.ForeignKey(Tag, on_delete=models.CASCADE)

    হ্যাঁ! যদি নিজে আলাদা PostTag টেবিল বানাতে, তাহলে ঠিক এভাবেই দুইটা ForeignKey ব্যবহার করতে হতো।
    '''

    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    body = models.TextField()                        # বড় টেক্সট (limit নেই)
    cover = models.ImageField(upload_to="covers/", blank=True)  # ইউজার আপলোড → MEDIA_ROOT/covers/
    status = models.CharField(max_length=10, choices=Status.choices, default=Status.DRAFT)
    created_at = models.DateTimeField(auto_now_add=True)  # শুধু তৈরির সময় অটো সেট
    updated_at = models.DateTimeField(auto_now=True)      # প্রতিবার save-এ আপডেট

    class Meta:
        ordering = ["-created_at"]                   # ডিফল্ট সর্ট: নতুন আগে

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        # অবজেক্টের "নিজের URL" — CreateView/UpdateView সফল হলে এখানে redirect করে
        return reverse("blog:post_detail", kwargs={"slug": self.slug})
```

**অন্যান্য গুরুত্বপূর্ণ ফিল্ড ও অপশন:**

| ফিল্ড | কাজ |
|---|---|
| `OneToOneField` | ১-১ সম্পর্ক (যেমন User ↔ Profile) |
| `EmailField`, `URLField` | ভ্যালিডেশনসহ CharField |
| `IntegerField`, `DecimalField(max_digits, decimal_places)` | সংখ্যা / টাকা-পয়সা |
| `BooleanField`, `DateField`, `DateTimeField`, `JSONField` | বুলিয়ান / তারিখ / JSON |
| `FileField`, `ImageField` | ফাইল আপলোড (ImageField-এ Pillow লাগে) |

| অপশন | অর্থ |
|---|---|
| `null=True` | DB-তে NULL অনুমোদিত (ডেটাবেজ লেভেল) |
| `blank=True` | ফর্ম ভ্যালিডেশনে খালি রাখা অনুমোদিত (ফর্ম লেভেল) |
| `default=...` | ডিফল্ট মান |
| `db_index=True` | ইনডেক্স তৈরি (দ্রুত search) |
| `unique=True` | ইউনিক কনস্ট্রেইন্ট |
| `on_delete` | `CASCADE` (সাথে মুছে), `SET_NULL`, `PROTECT` (মুছতে বাধা), `SET_DEFAULT`, `DO_NOTHING` |

> 💡 `null` vs `blank`: `null` = ডেটাবেজ কলাম NULL হতে পারে কি না;
> `blank` = ফর্মে ফাঁকা সাবমিট অনুমোদিত কি না। টেক্সট ফিল্ডে সাধারণত `null` এড়িয়ে `blank=True, default=""` ব্যবহার করা ভালো।

---

## ৭. Migrations

Migration = মডেলের পরিবর্তনকে ডেটাবেজ স্কিমাতে প্রয়োগ করার ভার্সন-কন্ট্রোল্ড স্ক্রিপ্ট।

```bash
python manage.py makemigrations        # মডেল দেখে migration ফাইল তৈরি (blog/migrations/0001_initial.py)
python manage.py migrate               # ফাইলগুলো DB-তে প্রয়োগ
python manage.py showmigrations        # কোনটা apply হয়েছে দেখা
python manage.py sqlmigrate blog 0001  # আসল SQL দেখা
python manage.py migrate blog 0001     # নির্দিষ্ট migration পর্যন্ত ফেরত যাওয়া (rollback)
```

ডেটা মাইগ্রেশন (স্কিমা না, ডেটা বদলাতে):

```bash
python manage.py makemigrations blog --empty -n fill_slugs
```

```python
# migration ফাইলের ভেতরে:
def fill_slugs(apps, schema_editor):
    Post = apps.get_model("blog", "Post")   # ঐ সময়ের ঐতিহাসিক মডেল — সরাসরি import করবেন না!
    for post in Post.objects.all():
        post.slug = slugify(post.title)
        post.save()

operations = [migrations.RunPython(fill_slugs, migrations.RunPython.noop)]
```

---

## ৮. ORM ও QuerySet API (সম্পূর্ণ)

DRF-তে যে ORM ব্যবহার করতেন এটাই — তবু ঝালাই করে নিন। **QuerySet অলস (lazy)** —
`filter()` চালালেই SQL যায় না; iterate/print/list করলে তবেই যায়।

```python
# ── তৈরি ──────────────────────────────────────────────
Post.objects.create(title="Hello", author=user)      # INSERT সাথে সাথে
p = Post(title="Hi"); p.save()                       # ম্যানুয়ালি save

# ── পড়া ──────────────────────────────────────────────
Post.objects.all()                    # SELECT *
Post.objects.get(pk=1)                # একটি row; না পেলে DoesNotExist, একাধিক পেলে MultipleObjectsReturned
Post.objects.filter(status="published")
Post.objects.exclude(status="draft")
Post.objects.first(); Post.objects.last()
Post.objects.count(); Post.objects.exists()

# ── Field lookups (WHERE শর্ত) ───────────────────────
Post.objects.filter(title__icontains="django")   # LIKE %django% (case-insensitive)
Post.objects.filter(created_at__year=2026)       # তারিখের অংশ
Post.objects.filter(created_at__gte=some_date)   # >= ; lte=<=, gt=>, lt=<
Post.objects.filter(id__in=[1, 2, 3])            # IN (...)
Post.objects.filter(body__startswith="আজ")
Post.objects.filter(category__name="Tech")       # FK ভেদ করে lookup (JOIN)
Post.objects.filter(tags__name="python")         # M2M ভেদ করে

# ── Q অবজেক্ট: OR / NOT শর্ত ─────────────────────────
from django.db.models import Q
Post.objects.filter(Q(title__icontains="django") | Q(body__icontains="django"))
Post.objects.filter(~Q(status="draft"))          # NOT

# ── F এক্সপ্রেশন: কলাম-টু-কলাম / অ্যাটমিক আপডেট ───────
from django.db.models import F
Post.objects.update(views=F("views") + 1)        # race-condition ছাড়া বাড়াও

# ── সর্ট / স্লাইস / ডিস্টিংক্ট ─────────────────────────
Post.objects.order_by("-created_at", "title")    # - মানে DESC
Post.objects.all()[:10]                          # LIMIT 10
Post.objects.values("title", "slug")             # dict-এর QuerySet (নির্দিষ্ট কলাম)
Post.objects.values_list("id", flat=True)        # শুধু মানের তালিকা
Post.objects.distinct()

# ── আপডেট / ডিলিট ────────────────────────────────────
Post.objects.filter(pk=1).update(status="published")  # bulk UPDATE (save() signal চলে না!)
post.delete()                                     # একক ডিলিট

# ── সম্পর্ক নেভিগেট করা ──────────────────────────────
post.author.username          # FK → সামনের দিক
user.posts.all()              # FK → উল্টো দিক (related_name)
post.tags.all(); post.tags.add(tag); post.tags.remove(tag)
category.posts.all()

# ── get_or_create / update_or_create ─────────────────
tag, created = Tag.objects.get_or_create(name="python")  # না থাকলে বানাও, (obj, bool) ফেরত

# ── শর্টকাট ফাংশন (ভিউতে বেশি লাগে) ──────────────────
from django.shortcuts import get_object_or_404, get_list_or_404
post = get_object_or_404(Post, slug=slug)   # না পেলে DoesNotExist-এর বদলে সুন্দর 404 পেজ
```

---

## ৯. Views — Function Based View (FBV)

View = একটি ফাংশন যা `HttpRequest` নেয়, `HttpResponse` ফেরত দেয়।

```python
from django.shortcuts import render, redirect, get_object_or_404
from django.core.paginator import Paginator
from django.db.models import Q

def post_list(request):
    # request.GET = URL-এর query params (?q=django&category=tech)
    query = request.GET.get("q", "")            # DRF-এর request.query_params-এর সমতুল্য

    posts = Post.objects.filter(status="published").select_related("author", "category")
    if query:
        posts = posts.filter(Q(title__icontains=query) | Q(body__icontains=query))

    # Pagination: ৫টি করে পোস্ট প্রতি পৃষ্ঠায়
    paginator = Paginator(posts, 5)
    page_obj = paginator.get_page(request.GET.get("page"))  # ভুল পেজ নম্বরও নিরাপদে হ্যান্ডেল করে

    # render(request, টেমপ্লেট, context) — context dict-এর key গুলো টেমপ্লেটে {{ ভেরিয়েবল }} হয়
    return render(request, "blog/post_list.html", {"page_obj": page_obj, "query": query})

def comment_add(request, slug):
    post = get_object_or_404(Post, slug=slug)
    if request.method == "POST":                # ফর্ম সাবমিট হলে
        form = CommentForm(request.POST)        # POST ডেটা দিয়ে form বাঁধা (bound form)
        if form.is_valid():                     # Serializer.is_valid()-এর মতোই
            comment = form.save(commit=False)   # DB-তে সেভ না করে অবজেক্ট নাও
            comment.post = post                 # বাকি ফিল্ড নিজে সেট করো
            comment.author = request.user
            comment.save()                      # এখন সেভ
            return redirect(post.get_absolute_url())  # PRG প্যাটার্ন: POST-এর পর redirect,
                                                      # যাতে রিফ্রেশে ডাবল সাবমিট না হয়
    else:
        form = CommentForm()                    # GET → খালি ফর্ম
    return render(request, "blog/comment_form.html", {"form": form, "post": post})
```

**HttpRequest-এর দরকারি অংশ:** `request.method`, `request.GET`, `request.POST`,
`request.FILES` (আপলোড), `request.user` (auth middleware দেয়), `request.session`,
`request.path`, `request.META` (headers)।

**HttpResponse পরিবার:** `HttpResponse("text")`, `render(...)`, `redirect(...)`,
`JsonResponse({...})` (হ্যাঁ, plain Django-তেও JSON দেওয়া যায়!),
`HttpResponseNotFound`, `FileResponse`, `Http404` exception raise করা।

---

## ১০. Views — Class Based View (CBV) ও Generic Views

DRF-এর `ListAPIView`/`RetrieveAPIView`-এর HTML সংস্করণ ভাবুন — নামও প্রায় একই।

```python
from django.views.generic import (
    ListView, DetailView, CreateView, UpdateView, DeleteView, TemplateView,
)
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.urls import reverse_lazy

class PostListView(ListView):
    model = Post                       # কোন মডেল
    template_name = "blog/post_list.html"   # না দিলে <app>/<model>_list.html খোঁজে
    context_object_name = "posts"      # টেমপ্লেটে {{ posts }} (ডিফল্ট object_list)
    paginate_by = 5                    # pagination অটো! page_obj/pageinator context-এ আসে

    def get_queryset(self):            # DRF-এর get_queryset() হুবহু একই ধারণা
        return Post.objects.filter(status="published")

class PostDetailView(DetailView):
    model = Post                       # URL-এ pk বা slug থাকলে অটো অবজেক্ট খুঁজে নেয়
    template_name = "blog/post_detail.html"
    context_object_name = "post"

class PostCreateView(LoginRequiredMixin, CreateView):  # লগইন ছাড়া ঢুকলে LOGIN_URL-এ পাঠায়
    model = Post
    form_class = PostForm              # DRF-এর serializer_class-এর সমতুল্য
    template_name = "blog/post_form.html"

    def form_valid(self, form):        # ভ্যালিডেশন পাসের পর, সেভের আগে হুক
        form.instance.author = self.request.user
        return super().form_valid(form)  # সেভ করে get_absolute_url()-এ redirect
        # DRF-এর perform_create()-এর মতোই ভাবুন

class PostUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Post
    form_class = PostForm

    def test_func(self):               # UserPassesTestMixin: True হলেই ঢুকতে দেবে
        return self.get_object().author == self.request.user  # শুধু লেখক নিজে এডিট করতে পারবে

class PostDeleteView(LoginRequiredMixin, DeleteView):
    model = Post
    success_url = reverse_lazy("blog:post_list")  # reverse_lazy: ক্লাস লোডের সময় URL ready নাও থাকতে পারে
    # ডিফল্টভাবে confirm পেজ দেখায় (<model>_confirm_delete.html), POST পেলে তবেই মুছে
```

**CBV-র ভেতরের চক্র:** `as_view()` → `dispatch()` → মেথড অনুযায়ী `get()`/`post()` →
`get_queryset()` / `get_object()` / `get_form()` / `form_valid()` / `get_context_data()`।
এই মেথডগুলো override করেই কাস্টমাইজ করা হয়।

```python
def get_context_data(self, **kwargs):
    ctx = super().get_context_data(**kwargs)  # ডিফল্ট context নাও
    ctx["extra"] = "আমার বাড়তি ডেটা"          # টেমপ্লেটে {{ extra }} পাবে
    return ctx
```

---

## ১১. Templates ও Django Template Language (DTL)

DRF-তে টেমপ্লেট লাগত না — plain Django-র UI এখানেই। ফাইল: `templates/blog/post_list.html`।

```django
{# এটা কমেন্ট — ব্রাউজারে যায় না #}

{# ১) ভেরিয়েবল: context dict থেকে আসে; dot দিয়ে attribute/dict-key/method চলে #}
<h1>{{ post.title }}</h1>
<p>{{ post.author.username }} — {{ post.created_at|date:"d M Y" }}</p>

{# ২) ফিল্টার: মান রূপান্তর করে (চেইন করা যায়) #}
{{ post.body|truncatewords:30 }}      {# প্রথম ৩০ শব্দ #}
{{ post.title|title }}                {# Title Case #}
{{ post.body|linebreaks }}            {# newline → <p>/<br> #}
{{ value|default:"কিছু নেই" }}        {# খালি হলে ডিফল্ট #}
{{ posts|length }}                    {# তালিকার দৈর্ঘ্য #}
{{ post.body|safe }}                  {# HTML escape বন্ধ — শুধু বিশ্বস্ত কনটেন্টে! #}

{# ৩) ট্যাগ: লজিক #}
{% for post in posts %}
    <h2>{{ post.title }}</h2>
    <p>পোস্ট নং {{ forloop.counter }}</p>   {# ১ থেকে গণনা; forloop.first/last-ও আছে #}
{% empty %}
    <p>কোনো পোস্ট নেই।</p>                  {# তালিকা খালি হলে #}
{% endfor %}

{% if user.is_authenticated %}
    <a href="{% url 'blog:post_create' %}">নতুন পোস্ট</a>   {# named URL → আসল path #}
{% else %}
    <a href="{% url 'accounts:login' %}">লগইন</a>
{% endif %}

{% csrf_token %}   {# প্রতিটি POST ফর্মে বাধ্যতামূলক — CSRF আক্রমণ ঠেকায় #}

{# অটো-এস্কেপিং: {{ }} সবসময় HTML escape করে → XSS থেকে রক্ষা (ডিফল্টেই নিরাপদ) #}
```

---

## ১২. Template Inheritance ও include

একটি base লেআউট বানিয়ে সব পেজ তার `block` ভরাট করে — কোড ডুপ্লিকেশন শূন্য।

```django
{# templates/base.html — সাইটের কঙ্কাল #}
{% load static %}
<!DOCTYPE html>
<html>
<head>
    <link rel="stylesheet" href="{% static 'css/style.css' %}">
    <title>{% block title %}আমার ব্লগ{% endblock %}</title>
</head>
<body>
    <nav>...সব পেজে একই navbar...</nav>

    {% if messages %}                        {# flash message (views থেকে messages.success(...)) #}
        {% for message in messages %}
            <div class="alert {{ message.tags }}">{{ message }}</div>
        {% endfor %}
    {% endif %}

    {% block content %}{% endblock %}        {# সন্তান টেমপ্লেট এখানে নিজের কনটেন্ট বসাবে #}
</body>
</html>
```

```django
{# templates/blog/post_list.html — সন্তান #}
{% extends "base.html" %}                    {# প্রথম লাইনেই extends #}

{% block title %}সব পোস্ট{% endblock %}      {# base-এর title block ওভাররাইড #}

{% block content %}
    {% for post in posts %}...{% endfor %}

    {% include "blog/includes/pagination.html" %}  {# ছোট অংশ আলাদা ফাইলে রেখে জোড়া লাগাও #}
{% endblock %}
```

---

## ১৩. Forms ও ModelForm

**এটাই DRF Serializer-এর HTML জগতের প্রতিরূপ।** ভ্যালিডেশন + HTML রেন্ডারিং দুটোই করে।

```python
from django import forms
from .models import Post, Comment

# সাধারণ Form — কোনো মডেল ছাড়াই (যেমন contact ফর্ম)
class ContactForm(forms.Form):
    name = forms.CharField(max_length=100, label="আপনার নাম")
    email = forms.EmailField()
    message = forms.CharField(widget=forms.Textarea)  # widget = HTML ইনপুটের ধরন

# ModelForm — মডেল থেকে অটো ফিল্ড+ভ্যালিডেশন (ModelSerializer-এর মতো)
class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ["title", "category", "tags", "body", "cover", "status"]  # ModelSerializer.Meta.fields-এর মতো
        # exclude = ["author"]  # উল্টোভাবে বাদও দিতে পারেন
        widgets = {
            "body": forms.Textarea(attrs={"rows": 8, "class": "form-control"}),  # HTML attribute কাস্টম
        }
        labels = {"title": "শিরোনাম"}

    # ফিল্ড-লেভেল ভ্যালিডেশন: clean_<fieldname>() — Serializer-এর validate_<field>() একই!
    def clean_title(self):
        title = self.cleaned_data["title"]      # cleaned_data = ভ্যালিডেট+টাইপ-কনভার্ট হওয়া ডেটা
        if len(title) < 5:
            raise forms.ValidationError("শিরোনাম কমপক্ষে ৫ অক্ষরের হতে হবে")
        return title

    # অবজেক্ট-লেভেল ভ্যালিডেশন: clean() — Serializer-এর validate()
    def clean(self):
        cleaned = super().clean()
        if cleaned.get("status") == "published" and not cleaned.get("body"):
            raise forms.ValidationError("খালি পোস্ট প্রকাশ করা যাবে না")
        return cleaned
```

**ভিউতে ফর্মের স্ট্যান্ডার্ড প্যাটার্ন (মুখস্থ রাখুন):**

```python
if request.method == "POST":
    form = PostForm(request.POST, request.FILES)  # ফাইল থাকলে request.FILES দিতেই হবে
    if form.is_valid():
        form.save()
        return redirect("blog:post_list")
else:
    form = PostForm()          # instance=obj দিলে এডিট ফর্ম হয় (UpdateView এটাই করে)
return render(request, "blog/post_form.html", {"form": form})
```

**টেমপ্লেটে:**

```django
<form method="post" enctype="multipart/form-data">  {# ফাইল আপলোডে enctype বাধ্যতামূলক #}
    {% csrf_token %}
    {{ form.as_p }}          {# প্রতিটি ফিল্ড <p>-তে মোড়ানো; .as_div/.as_table-ও আছে #}
    {# অথবা হাতে: {{ form.title.label_tag }} {{ form.title }} {{ form.title.errors }} #}
    <button type="submit">সেভ</button>
</form>
{{ form.non_field_errors }}  {# clean() থেকে আসা সাধারণ এরর #}
```

---

## ১৪. Admin Panel কাস্টমাইজেশন

Django-র সবচেয়ে বড় ফ্রি গিফট — মডেল রেজিস্টার করলেই CRUD UI:

```python
from django.contrib import admin
from .models import Post, Category, Comment

class CommentInline(admin.TabularInline):   # পোস্ট এডিট পেজেই কমেন্টগুলো দেখা/এডিট
    model = Comment
    extra = 0                                # বাড়তি খালি ফর্ম কয়টা

@admin.register(Post)                        # রেজিস্ট্রেশনের ডেকোরেটর পদ্ধতি
class PostAdmin(admin.ModelAdmin):
    list_display = ["title", "author", "status", "created_at"]  # তালিকার কলাম
    list_filter = ["status", "category", "created_at"]          # ডানপাশে ফিল্টার সাইডবার
    search_fields = ["title", "body"]                           # সার্চ বক্স
    prepopulated_fields = {"slug": ("title",)}                  # টাইটেল টাইপ করলে slug অটো
    list_editable = ["status"]                                  # তালিকা থেকেই এডিট
    date_hierarchy = "created_at"                               # তারিখভিত্তিক ড্রিল-ডাউন
    inlines = [CommentInline]
    actions = ["make_published"]                                # bulk action

    @admin.action(description="নির্বাচিত পোস্ট প্রকাশ করো")
    def make_published(self, request, queryset):
        queryset.update(status="published")
```

---

## ১৫. Authentication ও Authorization

Django-র বিল্ট-ইন `django.contrib.auth` — session-ভিত্তিক (JWT না)।

```python
# ── রেজিস্ট্রেশন (accounts/views.py দেখুন) ────────────
from django.contrib.auth.forms import UserCreationForm   # পাসওয়ার্ড-হ্যাশিংসহ রেডিমেড ফর্ম
from django.contrib.auth import login

def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()          # পাসওয়ার্ড অটো হ্যাশ হয় (make_password ভেতরে চলে)
            login(request, user)        # সাথে সাথে সেশন লগইন
            return redirect("blog:post_list")
    ...

# ── লগইন/লগআউট: বিল্ট-ইন ভিউই যথেষ্ট ──────────────────
from django.contrib.auth.views import LoginView, LogoutView
path("login/", LoginView.as_view(template_name="accounts/login.html"), name="login")
path("logout/", LogoutView.as_view(), name="logout")   # POST করতে হয় (Django 5+)

# ── পেজ প্রোটেক্ট করা ────────────────────────────────
from django.contrib.auth.decorators import login_required   # FBV-তে
@login_required
def dashboard(request): ...

from django.contrib.auth.mixins import LoginRequiredMixin   # CBV-তে (DRF permission_classes-এর বদলে)
class MyView(LoginRequiredMixin, ListView): ...

# ── পারমিশন চেক ──────────────────────────────────────
request.user.is_authenticated        # লগইন করা?
request.user.is_staff                # admin সাইটে ঢুকতে পারে?
request.user.is_superuser            # সব পারে?
request.user.has_perm("blog.add_post")   # নির্দিষ্ট পারমিশন (auth অটো তৈরি করে: add/change/delete/view)
user.set_password("raw"); user.save()    # ম্যানুয়ালি পাসওয়ার্ড সেট (হ্যাশ করে)
```

> ⚠️ **কাস্টম User মডেল:** আসল প্রজেক্ট শুরু করার আগেই `AbstractUser` দিয়ে কাস্টম User বানিয়ে
> `AUTH_USER_MODEL = "accounts.User"` সেট করা বেস্ট প্র্যাকটিস — পরে বদলানো খুব কষ্টের।
> শেখার প্রজেক্টে আমরা বিল্ট-ইন `User` + `OneToOne Profile` ব্যবহার করেছি।
> মডেলে ইউজার রেফার করুন `settings.AUTH_USER_MODEL` দিয়ে, সরাসরি `User` import না করে।

---

## ১৬. Sessions ও Cookies

HTTP stateless — সেশনই ইউজারকে "মনে রাখে"। Django সেশন ডেটা DB-তে রাখে, ব্রাউজারে শুধু `sessionid` cookie যায়।

```python
request.session["cart"] = [1, 2, 3]     # সেট (JSON-serializable ডেটা)
request.session.get("cart", [])         # পড়া
del request.session["cart"]             # মুছে ফেলা
request.session.set_expiry(3600)        # ১ ঘণ্টা পর expire

# নিচু-লেভেলের cookie (সাধারণত দরকার হয় না):
response = HttpResponse("ok")
response.set_cookie("theme", "dark", max_age=86400, httponly=True)
request.COOKIES.get("theme")
```

Login আসলে `login()` → সেশনে ইউজারের id রাখা → প্রতি রিকোয়েস্টে
`AuthenticationMiddleware` ঐ id দিয়ে `request.user` সেট করে। ব্যস, জাদু নেই।

---

## ১৭. Static ও Media Files

| | Static | Media |
|---|---|---|
| কী | ডেভেলপারের CSS/JS/logo | ইউজারের আপলোড (ছবি, ফাইল) |
| কোথায় | `static/`, app-এর `static/` | `MEDIA_ROOT` (যেমন `media/`) |
| সেটিং | `STATIC_URL`, `STATICFILES_DIRS` | `MEDIA_URL`, `MEDIA_ROOT` |
| টেমপ্লেটে | `{% static 'css/style.css' %}` | `{{ post.cover.url }}` |

```python
# settings.py
STATIC_URL = "static/"
STATICFILES_DIRS = [BASE_DIR / "static"]     # গ্লোবাল static ফোল্ডার
STATIC_ROOT = BASE_DIR / "staticfiles"       # collectstatic এখানে জমা করবে (প্রোডাকশন)
MEDIA_URL = "media/"
MEDIA_ROOT = BASE_DIR / "media"
```

```python
# urls.py — শুধু DEBUG=True তে Django নিজে media সার্ভ করে (প্রোডাকশনে Nginx করবে)
from django.conf import settings
from django.conf.urls.static import static
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
```

---

## ১৮. Middleware

Middleware = প্রতিটি request/response-এর উপর দিয়ে যাওয়া onion-এর স্তর।
DRF-তেও এগুলো চলত, শুধু আপনি খেয়াল করেননি। ক্রম: উপর→নিচে request, নিচে→উপরে response।

```python
# blog/middleware.py
import time

class RequestTimingMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response   # পরের স্তর (বা শেষে ভিউ) — একবারই সেট হয়

    def __call__(self, request):
        start = time.monotonic()           # ── ভিউ চলার আগে ──
        response = self.get_response(request)   # পরের middleware + view চলে
        duration = time.monotonic() - start     # ── ভিউ চলার পরে ──
        response["X-Request-Duration"] = f"{duration:.3f}s"  # হেডার যোগ
        return response
```

`settings.MIDDLEWARE` তালিকায় `"blog.middleware.RequestTimingMiddleware"` যোগ করলেই সক্রিয়।
বিল্ট-ইন উদাহরণ: `SecurityMiddleware`, `SessionMiddleware`, `CsrfViewMiddleware`,
`AuthenticationMiddleware`, `MessageMiddleware`।

---

## ১৯. Signals

Signal = "কিছু ঘটলে আমাকে জানাও" — decoupled ইভেন্ট সিস্টেম।

```python
# accounts/signals.py
from django.db.models.signals import post_save, pre_save
from django.dispatch import receiver
from django.contrib.auth.models import User
from .models import Profile

@receiver(post_save, sender=User)          # User সেভ হওয়ার পরে এই ফাংশন চলবে
def create_profile(sender, instance, created, **kwargs):
    # created=True মানে নতুন row (INSERT), False মানে UPDATE
    if created:
        Profile.objects.create(user=instance)   # নতুন ইউজারের জন্য অটো প্রোফাইল
```

```python
# signals কানেক্ট করতে হয় app চালুর সময় — apps.py-র ready() হুকে:
class AccountsConfig(AppConfig):
    name = "accounts"
    def ready(self):
        from . import signals   # import করলেই @receiver রেজিস্টার হয়ে যায়
```

দরকারি signals: `pre_save`/`post_save`, `pre_delete`/`post_delete`,
`m2m_changed`, `request_started`/`request_finished`।
⚠️ `queryset.update()` ও `bulk_create()` save-signals **চালায় না**।

---

## ২০. Context Processors

প্রতিটি টেমপ্লেটে বার বার একই ডেটা পাঠানোর বদলে এক জায়গায় লিখুন:

```python
# blog/context_processors.py
def site_info(request):
    # এই dict প্রতিটি render()-এর context-এ অটো মার্জ হবে
    return {"SITE_NAME": "আমার ব্লগ", "CURRENT_YEAR": 2026}
```

settings-এর `TEMPLATES.OPTIONS.context_processors`-এ পাথ যোগ করুন →
যেকোনো টেমপ্লেটে `{{ SITE_NAME }}` পাওয়া যাবে। বিল্ট-ইন `auth` processor-এর কারণেই `{{ user }}` সব জায়গায় থাকে।

---

## ২১. Custom Template Tags ও Filters

DTL-তে নিজের লজিক ঢোকানোর উপায়। ফাইল: `blog/templatetags/blog_extras.py`
(⚠️ `templatetags` ফোল্ডারে `__init__.py` লাগবে, এবং app `INSTALLED_APPS`-এ থাকতে হবে)।

```python
from django import template
register = template.Library()          # রেজিস্ট্রি — এখানেই ট্যাগ/ফিল্টার জমা হয়

@register.filter                        # ফিল্টার: {{ value|reading_time }}
def reading_time(text):
    return max(1, len(text.split()) // 200)   # ~২০০ শব্দ/মিনিট ধরে পড়ার সময়

@register.simple_tag                    # ট্যাগ: {% current_time "%Y" %} — যেকোনো মান ফেরত
def latest_posts(count=3):
    return Post.objects.filter(status="published")[:count]

@register.inclusion_tag("blog/includes/latest_posts.html")  # ট্যাগ + টেমপ্লেট রেন্ডার একসাথে
def show_latest_posts(count=3):
    return {"latest_posts": Post.objects.filter(status="published")[:count]}
```

টেমপ্লেটে ব্যবহার: `{% load blog_extras %}` তারপর `{{ post.body|reading_time }}` মিনিট,
`{% show_latest_posts 5 %}`।

---

## ২২. Management Commands

`manage.py`-তে নিজের কমান্ড যোগ করা (cron job, ডেটা ইমপোর্ট ইত্যাদিতে দারুণ কাজে লাগে):

```
blog/management/commands/seed_data.py   # ফোল্ডার স্ট্রাকচার বাধ্যতামূলক (+ __init__.py)
```

```python
from django.core.management.base import BaseCommand

class Command(BaseCommand):
    help = "ডেমো ডেটা ঢোকায়"

    def add_arguments(self, parser):          # CLI আর্গুমেন্ট: --posts 20
        parser.add_argument("--posts", type=int, default=10)

    def handle(self, *args, **options):
        ...
        self.stdout.write(self.style.SUCCESS("হয়ে গেছে!"))
```

চালানো: `python manage.py seed_data --posts 20`

---

## ২৩. ORM অ্যাডভান্সড: Optimization, Aggregation, Transactions

```python
# ── N+1 সমস্যা ও সমাধান (DRF-তেও একই কৌশল!) ──────────
posts = Post.objects.select_related("author", "category")
# FK/OneToOne → SQL JOIN-এ এক কোয়েরিতেই related অবজেক্ট আনে
posts = Post.objects.prefetch_related("tags")
# M2M/reverse-FK → আলাদা কোয়েরি + Python-এ জোড়া লাগায় (JOIN না)

# ── Aggregation / Annotation ─────────────────────────
from django.db.models import Count, Avg, Sum, Max
Post.objects.aggregate(total=Count("id"))            # পুরো টেবিলের উপর এক মান → dict
Category.objects.annotate(post_count=Count("posts")) # প্রতি row-তে গণনা যোগ → cat.post_count

# ── শুধু দরকারি কলাম / ভারী ফিল্ড বাদ ─────────────────
Post.objects.only("title", "slug")       # বাকি ফিল্ড দরকার হলে আলাদা কোয়েরি
Post.objects.defer("body")              # ভারী body কলাম লোড করো না

# ── Transaction: সব-নয়-কিছুই না ──────────────────────
from django.db import transaction
with transaction.atomic():
    order.save()
    inventory.update(stock=F("stock") - 1)   # মাঝপথে error হলে দুটোই rollback

# ── Bulk অপারেশন (দ্রুত, কিন্তু signal চলে না) ────────
Post.objects.bulk_create([Post(title=f"P{i}") for i in range(1000)])
Post.objects.bulk_update(posts, ["status"])

# ── ডিবাগ: আসল SQL দেখা ─────────────────────────────
print(Post.objects.filter(status="published").query)
from django.db import connection; print(connection.queries)
```

---

## ২৪. Caching

```python
# settings.py — ডেভেলপমেন্টে লোকাল-মেমরি ক্যাশ
CACHES = {"default": {"BACKEND": "django.core.cache.backends.locmem.LocMemCache"}}
# প্রোডাকশনে Redis: django.core.cache.backends.redis.RedisCache, LOCATION="redis://127.0.0.1:6379"

# পুরো ভিউ ক্যাশ (৫ মিনিট):
from django.views.decorators.cache import cache_page
@cache_page(60 * 5)
def post_list(request): ...

# নিচু-লেভেল API:
from django.core.cache import cache
cache.set("stats", data, timeout=300)
data = cache.get("stats")

# টেমপ্লেট অংশ ক্যাশ:
# {% load cache %}{% cache 500 sidebar %}...{% endcache %}
```

---

## ২৫. Testing

```python
from django.test import TestCase, Client
from django.urls import reverse

class PostTests(TestCase):
    def setUp(self):
        # প্রতিটি টেস্টের আগে চলে; টেস্ট-DB আলাদা, আসল ডেটা অক্ষত থাকে
        self.user = User.objects.create_user("tester", password="pass1234!")
        self.post = Post.objects.create(title="Test Post", author=self.user, status="published")

    def test_list_page(self):
        response = self.client.get(reverse("blog:post_list"))  # DRF APIClient-এর বদলে self.client
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Test Post")             # HTML-এ টেক্সট আছে?
        self.assertTemplateUsed(response, "blog/post_list.html")

    def test_create_requires_login(self):
        response = self.client.get(reverse("blog:post_create"))
        self.assertEqual(response.status_code, 302)            # লগইন পেজে redirect

    def test_logged_in_create(self):
        self.client.force_login(self.user)                     # লগইন সিমুলেট
        response = self.client.post(reverse("blog:post_create"), {
            "title": "নতুন পোস্ট", "body": "কনটেন্ট", "status": "draft",
        })
        self.assertEqual(Post.objects.count(), 2)
```

চালানো: `python manage.py test` / `python manage.py test blog.tests.PostTests.test_list_page`

---

## ২৬. Security

Django ডিফল্টেই অনেক কিছু ঠিক করে রাখে — জানুন কী কী:

| ঝুঁকি | Django-র ঢাল |
|---|---|
| SQL Injection | ORM সবসময় parameterized query করে (raw SQL-এ প্যারামিটার দিন) |
| XSS | টেমপ্লেট অটো-escape; `|safe` শুধু বিশ্বস্ত HTML-এ |
| CSRF | `{% csrf_token %}` + `CsrfViewMiddleware` |
| Clickjacking | `XFrameOptionsMiddleware` |
| পাসওয়ার্ড চুরি | PBKDF2/Argon2 হ্যাশিং (কখনো plain-text না) |

প্রোডাকশন চেকলিস্ট: `DEBUG=False`, শক্ত `SECRET_KEY` (env থেকে), সঠিক `ALLOWED_HOSTS`,
`SECURE_SSL_REDIRECT=True`, `SESSION_COOKIE_SECURE=True`, `CSRF_COOKIE_SECURE=True`,
`python manage.py check --deploy` চালান।

---

## ২৭. Email, Pagination, Messages, i18n

```python
# ── Flash Messages (এক রিকোয়েস্ট পরে দেখানো হয়, তারপর উধাও) ──
from django.contrib import messages
messages.success(request, "পোস্ট সেভ হয়েছে!")   # levels: debug/info/success/warning/error
# base.html-এ {% for message in messages %} লুপে দেখানো হয়

# ── Email ──
from django.core.mail import send_mail
send_mail("বিষয়", "বার্তা", "from@site.com", ["to@user.com"])
# ডেভেলে console backend: EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"

# ── i18n (অনুবাদ) ──
from django.utils.translation import gettext as _
msg = _("Welcome")            # কোডে
# টেমপ্লেটে: {% load i18n %}{% trans "Welcome" %}
# python manage.py makemessages -l bn → .po ফাইলে অনুবাদ → compilemessages

# ── Timezone-aware সময় ──
from django.utils import timezone
now = timezone.now()          # datetime.now() না! USE_TZ=True হলে UTC-aware
```

Pagination ইতিমধ্যে §৯ (FBV: `Paginator`) ও §১০ (CBV: `paginate_by`) দেখানো হয়েছে।

---

## ২৮. Deployment

```bash
# ১) চেক ও static সংগ্রহ
python manage.py check --deploy
python manage.py collectstatic

# ২) WSGI সার্ভার (runserver কখনো প্রোডাকশনে না!)
pip install gunicorn
gunicorn config.wsgi:application --bind 0.0.0.0:8000 --workers 3

# ৩) সামনে Nginx: HTTPS টার্মিনেশন + static/media সার্ভ + gunicorn-এ proxy
# ৪) ডেটাবেজ: PostgreSQL; সেটিংস env ভেরিয়েবল থেকে (SECRET_KEY, DB URL...)
# ৫) প্রসেস ম্যানেজার: systemd / supervisor / Docker
```

আর্কিটেকচার: `ব্রাউজার → Nginx (static/media + SSL) → Gunicorn (WSGI) → Django → PostgreSQL`

---

## ২৯. এই প্রজেক্ট রান করার নিয়ম

```bash
cd django_mastery
python -m venv venv && source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt

python manage.py migrate            # টেবিল তৈরি
python manage.py seed_data          # ডেমো ইউজার/ক্যাটাগরি/পোস্ট/কমেন্ট + superuser
python manage.py runserver
```

তারপর ব্রাউজারে:

| URL | কী দেখবেন |
|---|---|
| http://127.0.0.1:8000/ | পোস্ট তালিকা (FBV + search + pagination) |
| http://127.0.0.1:8000/post/\<slug\>/ | পোস্ট ডিটেইল (CBV) + কমেন্ট ফর্ম |
| http://127.0.0.1:8000/new/ | নতুন পোস্ট (CreateView, লগইন লাগবে) |
| http://127.0.0.1:8000/accounts/register/ | রেজিস্ট্রেশন |
| http://127.0.0.1:8000/accounts/login/ | লগইন |
| http://127.0.0.1:8000/accounts/profile/ | প্রোফাইল (signal-এ তৈরি OneToOne) |
| http://127.0.0.1:8000/admin/ | অ্যাডমিন প্যানেল |

**ডেমো অ্যাকাউন্ট (seed_data তৈরি করে):** superuser `admin` / `Admin1234!`, সাধারণ ইউজার `rahim` / `Test1234!`

টেস্ট চালাতে: `python manage.py test`

---

## ৩০. প্রজেক্ট ফাইল ম্যাপ — কোন ফাইলে কী শিখবেন

| ফাইল | টপিক |
|---|---|
| `config/settings.py` | সব সেটিং, INSTALLED_APPS, TEMPLATES, MIDDLEWARE, AUTH |
| `config/urls.py` | root routing, include, media serving |
| `blog/models.py` | FK/M2M/OneToOne, choices, Meta, manager, slug, get_absolute_url |
| `blog/views.py` | FBV, ListView বনাম FBV pagination, DetailView, Create/Update/DeleteView, mixins, PRG |
| `blog/urls.py` | path converters, app_name namespace |
| `blog/forms.py` | ModelForm, widgets, clean_*, clean() |
| `blog/admin.py` | ModelAdmin, inline, actions, prepopulated slug |
| `blog/middleware.py` | custom middleware, timing header |
| `blog/context_processors.py` | গ্লোবাল টেমপ্লেট ভেরিয়েবল |
| `blog/templatetags/blog_extras.py` | custom filter, simple_tag, inclusion_tag |
| `blog/management/commands/seed_data.py` | custom command |
| `blog/tests.py` | TestCase, client, assertions |
| `accounts/models.py` | OneToOne Profile |
| `accounts/signals.py` + `apps.py` | post_save signal, ready() hook |
| `accounts/views.py` + `forms.py` | register, LoginView/LogoutView, profile edit |
| `templates/base.html` | inheritance, static, messages, url tag |
| `templates/blog/*.html` | DTL লুপ/ফিল্টার/ফর্ম/pagination |

**পড়ার ক্রম সাজেশন:** settings → urls → models → views → templates → forms →
admin → auth → signals/middleware → tests → বাকি অ্যাডভান্সড টপিক।

শুভকামনা! 🚀
