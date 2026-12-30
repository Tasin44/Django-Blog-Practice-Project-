"""কাস্টম টেমপ্লেট ট্যাগ ও ফিল্টার — DTL-তে নিজের লজিক ঢোকানোর উপায়।

ব্যবহার: টেমপ্লেটের শুরুতে {% load blog_extras %}
নিয়ম: ফাইলটা app-এর templatetags/ ফোল্ডারে থাকতে হবে, app INSTALLED_APPS-এ থাকতে হবে।
"""
from django import template

from blog.models import Post

# Library = রেজিস্ট্রি; @register.* ডেকোরেটর এখানেই ট্যাগ/ফিল্টার জমা করে
register = template.Library()


@register.filter  # ফিল্টার: {{ post.body|reading_time }} — একটা মান নিয়ে রূপান্তর করে
def reading_time(text):
    """আনুমানিক পড়ার সময় (মিনিট) — মিনিটে ~২০০ শব্দ ধরে।"""
    if not text:
        return 0
    return max(1, len(text.split()) // 200)


@register.simple_tag  # ট্যাগ: {% latest_posts 3 as recent %} — যেকোনো মান ফেরত দিতে পারে
def latest_posts(count=3):
    """সর্বশেষ প্রকাশিত পোস্ট — সাইডবারে দেখানোর জন্য।"""
    return Post.objects.published()[:count]


@register.inclusion_tag("blog/includes/latest_posts.html")
def show_latest_posts(count=3):
    """ট্যাগ + টেমপ্লেট রেন্ডার একসাথে: {% show_latest_posts 5 %}
    ফেরত দেওয়া dict দিয়ে ঐ ছোট টেমপ্লেট রেন্ডার হয়ে জায়গায় বসে যায়।"""
    return {"latest_posts": Post.objects.published()[:count]}
