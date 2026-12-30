"""Root URLconf — সব HTTP রিকোয়েস্ট প্রথমে এখানেই আসে।

Django উপর থেকে নিচে urlpatterns মিলিয়ে দেখে; প্রথম ম্যাচ পাওয়া ভিউ চালায়।
DRF-এর router-এর বদলে এখানে path()/include() হাতে লিখি।
"""
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    # /admin/ → Django-র বিল্ট-ইন অ্যাডমিন সাইট (login, CRUD UI সব ফ্রি)
    path("admin/", admin.site.urls),

    # /accounts/ দিয়ে শুরু সব URL → accounts app-এর নিজের urls.py-তে পাঠানো হয়
    # include() দিয়ে বড় URLconf ভেঙে app-ভিত্তিক রাখা হয় (modularity)
    path("accounts/", include("accounts.urls")),

    # বাকি সব (রুট "/" সহ) → blog app। সাধারণত সবচেয়ে "greedy" প্যাটার্ন শেষে রাখি।
    path("", include("blog.urls")),
]

# DEBUG=True থাকা অবস্থায় Django নিজেই media ফাইল সার্ভ করে দিক।
# প্রোডাকশনে (DEBUG=False) এই লাইন কিছুই করে না — Nginx/WhiteNoise সামলাবে।
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
