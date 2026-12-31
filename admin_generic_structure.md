# Django `admin.py` — Generic Structure & Visual Guide

`admin.py` হলো তোমার ডাটাবেসের রেডিমেড ড্যাশবোর্ড (`/admin/`)। কোনো HTML, View বা Form না লিখেই তুমি এখান থেকে ডেটা দেখতে, অ্যাড, এডিট, ডিলিট ও সার্চ করতে পারবে।

---

## ১. `admin.py` লেখার ২টা লেভেল

### লেভেল ১ (একদম বেসিক — ১ লাইন)

```python
admin.site.register(Post)
```

এটুকু লিখলেই `/admin/`-এ `Post` চলে আসে। কিন্তু তখন শুধু `title` দেখায়—সার্চ, ফিল্টার বা কলাম কিছুই থাকে না।

### লেভেল ২ (প্রফেশনাল — `ModelAdmin`)

```python
@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = [...]
    list_filter = [...]
    search_fields = [...]
```

এটা দিয়েই অ্যাডমিন প্যানেলকে শক্তিশালী করা হয়।

---

## ২. `admin.py`-এর সার্বজনীন কাঠামো (Structure)

যেকোনো মডেলের জন্য `admin.py` লেখার টেমপ্লেট একটাই:

```python
from django.contrib import admin
from .models import Post, Comment


# (ঐচ্ছিক) ১. Inline — এক মডেলের ভেতরে অন্য মডেল দেখাতে
class CommentInline(admin.TabularInline):
    model = Comment
    extra = 0


# ২. আসল Admin ক্লাস
@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    # তালিকা পেজ (List Page)
    list_display = [...]        # কোন কোন কলাম দেখাবে
    list_filter = [...]         # ডানপাশের ফিল্টার
    search_fields = [...]       # উপরের সার্চ বক্স
    list_editable = [...]       # লিস্ট থেকেই সরাসরি এডিট
    date_hierarchy = "..."      # তারিখ অনুযায়ী নেভিগেশন

    # ফর্ম/এডিট পেজ (Edit Page)
    prepopulated_fields = {...} # অটো-ফিল (যেমন title → slug)
    filter_horizontal = [...]   # ManyToMany এর সুন্দর বক্স
    readonly_fields = [...]     # শুধু দেখা যাবে, এডিট করা যাবে না
    inlines = [CommentInline]   # নিচে রিলেটেড মডেল (যেমন কমেন্ট)

    # বাল্ক অ্যাকশন (Bulk Actions)
    actions = ["make_published"]

    @admin.action(description="নির্বাচিত পোস্ট প্রকাশ করো")
    def make_published(self, request, queryset):
        queryset.update(status="published")
```

---

## ৩. তোমার `admin.py`-এর ফিচারগুলো এক নজরে

| ফিচার | কী কাজ করে? | সহজ উদাহরণ |
| --- | --- | --- |
| `list_display` | টেবিলের কলাম ঠিক করে | `["title", "author", "status"]` |
| `list_filter` | ডানপাশে ফিল্টার সাইডবার বানায় | `["status", "category"]` |
| `search_fields` | ওপরে সার্চ বক্স বানায় (`__` দিয়ে FK ফিল্ডেও সার্চ হয়) | `["title", "author__username"]` |
| `prepopulated_fields` | একটা ফিল্ড লিখলে আরেকটা অটো টাইপ হয় (JS দিয়ে) | `{"slug": ("title",)}` |
| `list_editable` | ভেতরে না ঢুকেই লিস্ট পেজ থেকে এডিট করা যায় *(এটি `list_display`-তেও থাকতে হবে)* | `["status"]` |
| `date_hierarchy` | ওপরে সাল → মাস → দিন অনুযায়ী তারিখ নেভিগেশন দেখায় | `"created_at"` |
| `filter_horizontal` | `ManyToManyField` (যেমন `tags`)-এর জন্য বাম-ডান বাছাই বক্স বানায় | `["tags"]` |
| `inlines` | একটা `Post` ওপেন করলে তার নিচেই সব `Comment` দেখায়/এডিট করা যায় | `[CommentInline]` |
| `readonly_fields` | ফিল্ডটা দেখা যাবে কিন্তু বদলানো যাবে না | `["created_at"]` |
| `actions` | অনেকগুলো রো চেকবক্সে সিলেক্ট করে এক ক্লিকে সবগুলোর ওপর কাজ | `["make_published", "make_draft"]` |

**ছোট একটা টিপ:**
- `TabularInline` = কমেন্টগুলো পাশাপাশি টেবিল আকারে দেখাবে (ছোট ফর্মের জন্য ভালো)।
- `StackedInline` = একটার নিচে একটা বড় ফর্ম আকারে দেখাবে।

---

## ৪. নিজে লেখার শর্ট চেকলিস্ট

1. `from django.contrib import admin` এবং মডেলগুলো ইম্পোর্ট করো।
2. প্রতিটা মডেলের জন্য `@admin.register(ModelName)` দিয়ে ক্লাস বানাও।
3. অন্তত `list_display` আর `search_fields` দাও।
4. দরকারমতো `list_filter`, `list_editable`, `inlines`, `actions` যোগ করো।
5. ব্রাউজারে `/admin/` রিফ্রেশ করলেই সাথে সাথে পরিবর্তন দেখতে পাবে!

*(মনে রেখো: `admin.py`-তে পরিবর্তন করলে `makemigrations`/`migrate` করার দরকার হয় না।)*

---

## ৫. Explanation of `class PostAdmin(admin.ModelAdmin)` from Django Admin UX

তোমার ৩টা স্ক্রিনশটের প্রতিটি অংশ `blog/admin.py`-এর ঠিক কোন লাইন থেকে তৈরি হয়েছে, নিচে একদম মিলিয়ে দেখো:

### ১. স্ক্রিনশট ১ ও ২ (`Add post` পেজ)

| স্ক্রিনে যা দেখছো | `blog/admin.py`-এর যে লাইন থেকে এসেছে |
| --- | --- |
| **Tags:** বাম-ডান দুই বক্স (`Available Tags` ↔ `Chosen Tags`) | `filter_horizontal = ["tags"]` |
| **Title:** `New Book` লেখার সাথে সাথে **Slug:** `new-book` অটো আসা | `prepopulated_fields = {"slug": ("title",)}` |
| নিচে **`COMMENTS`** নামের টেবিল + `+ Add another Comment` | `inlines = [CommentInline]` এবং `class CommentInline(admin.TabularInline)` |
| `COMMENTS` টেবিলে `CREATED AT` ঘরে ইনপুট বক্স না থেকে শুধু `-` থাকা | `CommentInline`-এর `readonly_fields = ["created_at"]` |
| `Author`, `Category`, `Title`, `Body`, `Cover Image`, `Status`, `Views count` | এগুলো সরাসরি `blog/models.py`-এর `Post` মডেলের ফিল্ড থেকে অটো এসেছে |

### ২. স্ক্রিনশট ৩ (`Select post to change` — লিস্ট পেজ)

| স্ক্রিনে যা দেখছো | `blog/admin.py`-এর যে লাইন থেকে এসেছে |
| --- | --- |
| ওপরে **Search বক্স** | `search_fields = ["title", "body", "author__username"]` |
| সার্চের নিচে **`‹ 2026  December 31`** (তারিখ নেভিগেশন) | `date_hierarchy = "created_at"` |
| **`Action: [---------] Go`** ড্রপডাউন | `actions = ["make_published", "make_draft"]` |
| টেবিলের ৬টা কলাম (`TITLE`, `AUTHOR`, `CATEGORY`, `STATUS`, `VIEWS COUNT`, `CREATED AT`) | `list_display = ["title", "author", "category", "status", "views_count", "created_at"]` |
| **`STATUS`** কলামে সরাসরি ড্রপডাউন (`Published v`) + নিচে **`Save`** বাটন | `list_editable = ["status"]` |
| ডানপাশের **`FILTER`** সাইডবার (`By Status`, `By Category`, `By created at`) | `list_filter = ["status", "category", "created_at"]` |

*(ছোট নোট: বাম সাইডবারে এখনো যে `ব্লগ` ও `অ্যাকাউন্ট` বাংলায় দেখাচ্ছে, ওগুলো এসেছে `blog/apps.py` এবং `accounts/apps.py`-এর `verbose_name` থেকে। চাইলে ওগুলোও ইংরেজি করে দিতে পারি।)*
