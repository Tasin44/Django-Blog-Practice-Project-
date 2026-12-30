"""Admin রেজিস্ট্রেশন — মডেলকে /admin/ UI-তে যুক্ত করা।

শুধু admin.site.register(Post) করলেই CRUD পেজ পাওয়া যায়;
ModelAdmin দিয়ে সেটাকে শক্তিশালী করা হয়।
"""
from django.contrib import admin

from .models import Category, Comment, Post, Tag


class CommentInline(admin.TabularInline):
    """পোস্ট এডিট পেজের ভেতরেই কমেন্টের তালিকা/এডিট (StackedInline দিলে বড় ফর্ম হয়)।"""

    model = Comment
    extra = 0          # কয়টা বাড়তি খালি ফর্ম দেখাবে — ০ মানে শুধু বিদ্যমানগুলো
    readonly_fields = ["created_at"]


@admin.register(Post)  # ডেকোরেটর দিয়ে রেজিস্ট্রেশন
class PostAdmin(admin.ModelAdmin):
    # তালিকা পেজের কলামগুলো
    list_display = ["title", "author", "category", "status", "views_count", "created_at"]
    # ডানপাশের ফিল্টার সাইডবার
    list_filter = ["status", "category", "created_at"]
    # উপরের সার্চ বক্স কোন ফিল্ডে খুঁজবে (author__username = FK ভেদ করে)
    search_fields = ["title", "body", "author__username"]
    # টাইটেল টাইপ করার সাথে সাথে slug অটো-ভরাট (JS দিয়ে)
    prepopulated_fields = {"slug": ("title",)}
    # তালিকা পেজ থেকেই সরাসরি এডিটযোগ্য কলাম (list_display-তেও থাকতে হবে)
    list_editable = ["status"]
    # তারিখ অনুযায়ী উপরে ড্রিল-ডাউন নেভিগেশন
    date_hierarchy = "created_at"
    # M2M ফিল্ডে দুই-পাশের বাছাই UI
    filter_horizontal = ["tags"]
    inlines = [CommentInline]
    # bulk action: তালিকায় চেকবক্স দিয়ে বেছে একসাথে কাজ
    actions = ["make_published", "make_draft"]

    @admin.action(description="নির্বাচিত পোস্ট প্রকাশ করো")
    def make_published(self, request, queryset):
        # queryset.update() = এক SQL-এ bulk আপডেট (দ্রুত; তবে save()/signal চলে না)
        updated = queryset.update(status=Post.Status.PUBLISHED)
        self.message_user(request, f"{updated}টি পোস্ট প্রকাশিত হয়েছে।")

    @admin.action(description="নির্বাচিত পোস্ট খসড়ায় ফেরত নাও")
    def make_draft(self, request, queryset):
        queryset.update(status=Post.Status.DRAFT)


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ["name", "slug"]
    prepopulated_fields = {"slug": ("name",)}


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    search_fields = ["name"]


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ["author", "post", "active", "created_at"]
    list_filter = ["active", "created_at"]
    list_editable = ["active"]  # মডারেশন: তালিকা থেকেই approve/hide
