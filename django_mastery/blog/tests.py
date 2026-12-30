"""টেস্ট — Django TestCase প্রতিটি টেস্টের জন্য আলাদা ট্রানজ্যাকশন-রোলব্যাক করা
টেস্ট-ডেটাবেজ ব্যবহার করে; আসল db.sqlite3 অক্ষত থাকে।

চালানো: python manage.py test
DRF-এর APIClient-এর বদলে এখানে self.client (Django test Client)।
"""
from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import Post


class PostModelTests(TestCase):
    """মডেল-লেভেল আচরণের টেস্ট।"""

    def setUp(self):
        # প্রতিটি টেস্ট মেথডের আগে নতুন করে চলে — টেস্টগুলো একে অন্য থেকে বিচ্ছিন্ন
        self.user = User.objects.create_user("writer", password="pass1234!")

    def test_slug_auto_generated(self):
        # save() override ঠিকমতো slug বানাচ্ছে কি না
        post = Post.objects.create(title="Hello Django World", author=self.user)
        self.assertEqual(post.slug, "hello-django-world")

    def test_duplicate_title_gets_unique_slug(self):
        # একই টাইটেল দুইবার → slug সংঘর্ষে -2 যুক্ত হয় কি না
        p1 = Post.objects.create(title="Same Title", author=self.user)
        p2 = Post.objects.create(title="Same Title", author=self.user)
        self.assertNotEqual(p1.slug, p2.slug)

    def test_get_absolute_url(self):
        post = Post.objects.create(title="URL Test", author=self.user)
        self.assertEqual(post.get_absolute_url(), f"/post/{post.slug}/")


class PostViewTests(TestCase):
    """ভিউ/URL/টেমপ্লেট ইন্টিগ্রেশন টেস্ট।"""

    def setUp(self):
        self.user = User.objects.create_user("writer", password="pass1234!")
        self.published = Post.objects.create(
            title="Published Post", body="সবার জন্য উন্মুক্ত",
            author=self.user, status=Post.Status.PUBLISHED,
        )
        self.draft = Post.objects.create(
            title="Secret Draft", body="লুকানো খসড়া",
            author=self.user, status=Post.Status.DRAFT,
        )

    def test_list_shows_only_published(self):
        # reverse() দিয়ে named URL থেকে পাথ বানাই — URL হার্ডকোড করি না
        response = self.client.get(reverse("blog:post_list"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Published Post")       # HTML-ে প্রকাশিত পোস্ট আছে
        self.assertNotContains(response, "Secret Draft")      # খসড়া নেই
        self.assertTemplateUsed(response, "blog/post_list.html")  # সঠিক টেমপ্লেট ব্যবহার হয়েছে

    def test_draft_detail_returns_404(self):
        # খসড়া পোস্টের সরাসরি URL → get_queryset সীমিত করায় 404 হওয়া উচিত
        response = self.client.get(self.draft.get_absolute_url())
        self.assertEqual(response.status_code, 404)

    def test_search_filters_posts(self):
        response = self.client.get(reverse("blog:post_list"), {"q": "Published"})
        self.assertContains(response, "Published Post")

    def test_create_requires_login(self):
        # LoginRequiredMixin: অজ্ঞাত ইউজার → লগইন পেজে redirect (302)
        response = self.client.get(reverse("blog:post_create"))
        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse("accounts:login"), response.url)

    def test_logged_in_user_can_create(self):
        self.client.force_login(self.user)  # পাসওয়ার্ড ছাড়াই সেশন লগইন সিমুলেট
        response = self.client.post(reverse("blog:post_create"), {
            "title": "টেস্ট থেকে নতুন পোস্ট",
            "body": "কনটেন্ট আছে",
            "status": Post.Status.DRAFT,
        })
        # সফল POST → redirect; author অটো সেট হয়েছে কি না যাচাই
        self.assertEqual(response.status_code, 302)
        self.assertTrue(Post.objects.filter(title="টেস্ট থেকে নতুন পোস্ট", author=self.user).exists())

    def test_other_user_cannot_edit(self):
        # UserPassesTestMixin: লেখক নন → 403 Forbidden
        other = User.objects.create_user("intruder", password="pass1234!")
        self.client.force_login(other)
        response = self.client.get(reverse("blog:post_update", kwargs={"slug": self.published.slug}))
        self.assertEqual(response.status_code, 403)

    def test_comment_add(self):
        self.client.force_login(self.user)
        response = self.client.post(
            reverse("blog:comment_add", kwargs={"slug": self.published.slug}),
            {"body": "দারুণ লেখা!"},
        )
        self.assertEqual(response.status_code, 302)  # PRG redirect
        self.assertEqual(self.published.comments.count(), 1)
