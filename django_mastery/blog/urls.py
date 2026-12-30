"""blog app-এর URLconf — config/urls.py-র include() এখানে পাঠায়।

path("রুট", ভিউ, name="নাম") — name দিলে reverse()/ {% url %} দিয়ে
URL হার্ডকোড না করে রেফার করা যায়। রুট বদলালেও লিংক ভাঙে না।
"""
from django.urls import path, register_converter

from . import views
from .converters import UnicodeSlugConverter

# কাস্টম converter রেজিস্টার: এখন থেকে <uslug:...> লেখা যাবে।
# দরকার কেন? বিল্ট-ইন slug converter বাংলা অক্ষর ম্যাচ করে না (README §৫ দেখুন)
register_converter(UnicodeSlugConverter, "uslug")

# namespace: টেমপ্লেটে {% url 'blog:post_list' %} — অন্য app-এর একই নামের সাথে সংঘর্ষ এড়ায়
app_name = "blog"

urlpatterns = [
    # "" = সাইটের রুট (/)। FBV হলে সরাসরি ফাংশনের নাম দিই।
    path("", views.post_list, name="post_list"),

    # <uslug:slug> = আমাদের কাস্টম converter (converters.py)। URL-এর ঐ অংশ
    # slug ভেরিয়েবল হয়ে ভিউর আর্গুমেন্ট হয়। বিল্ট-ইন: int, str, slug, uuid, path।
    # CBV হলে .as_view() বাধ্যতামূলক — এটা প্রতি রিকোয়েস্টে নতুন ভিউ ইনস্ট্যান্স চালায়
    path("post/<uslug:slug>/", views.PostDetailView.as_view(), name="post_detail"),

    path("new/", views.PostCreateView.as_view(), name="post_create"),
    path("post/<uslug:slug>/edit/", views.PostUpdateView.as_view(), name="post_update"),
    path("post/<uslug:slug>/delete/", views.PostDeleteView.as_view(), name="post_delete"),

    # কমেন্ট: একই পোস্টের সাব-রুট
    path("post/<uslug:slug>/comment/", views.comment_add, name="comment_add"),

    path("about/", views.about, name="about"),
]
