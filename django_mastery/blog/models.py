"""মডেল = ডেটাবেজ টেবিলের Python রূপ।

এখানে ৪টি মডেল দেখানো হয়েছে:
  Category ──(FK)──▶ Post ◀──(M2M)── Tag
                      ▲
                      └──(FK)── Comment

DRF-তে যে models.py লিখতেন, হুবহু সেই জিনিস — শুধু এখানে
টেমপ্লেট/ফর্ম/admin-ও এই মডেল থেকেই চলে।
"""
from django.conf import settings
from django.db import models
from django.urls import reverse
from django.utils.text import slugify


class Category(models.Model):
    """পোস্টের ক্যাটাগরি — একটি ক্যাটাগরিতে অনেক পোস্ট (One-to-Many-র "এক" পাশ)।"""

    name = models.CharField(max_length=100, verbose_name="নাম")  # VARCHAR(100)
    # SlugField: URL-বান্ধব টেক্সট (ছোট হাতের অক্ষর, সংখ্যা, হাইফেন)।
    # unique=True → DB ইউনিক ইনডেক্স; একই slug দুইবার হলে IntegrityError
    slug = models.SlugField(unique=True, allow_unicode=True)

    class Meta:
        verbose_name_plural = "categories"  # না দিলে admin-এ "Categorys" দেখাত
        ordering = ["name"]                 # ডিফল্ট সর্ট

    def __str__(self):
        # admin dropdown, shell, টেমপ্লেটে {{ category }} — সব জায়গায় এই টেক্সট দেখায়
        return self.name


class Tag(models.Model):
    """ট্যাগ — Many-to-Many সম্পর্কের অন্য পাশ।"""

    name = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.name


class PostQuerySet(models.QuerySet):
    """কাস্টম QuerySet — চেইনযোগ্য কুয়েরি মেথড এক জায়গায় রাখার কৌশল।"""

    def published(self):
        # শুধু প্রকাশিত পোস্ট; ব্যবহার: Post.objects.published()
        return self.filter(status=Post.Status.PUBLISHED)


class Post(models.Model):
    """ব্লগ পোস্ট — প্রজেক্টের প্রধান মডেল। FK, M2M, choices, manager সব এখানে।"""

    class Status(models.TextChoices):
        # TextChoices = টাইপ-নিরাপদ enum। DB-তে "draft" সেভ হয়, UI-তে "খসড়া" দেখায়।
        # ব্যবহার: Post.Status.DRAFT; ফর্মে অটো dropdown হয়
        DRAFT = "draft", "খসড়া"
        PUBLISHED = "published", "প্রকাশিত"

    # ── সম্পর্ক (Relations) ──────────────────────────────────
    # ForeignKey = Many-to-One। ইউজার মুছলে তার পোস্টও মুছবে (CASCADE)।
    # settings.AUTH_USER_MODEL ব্যবহার করা বেস্ট প্র্যাকটিস — ভবিষ্যতে কাস্টম User-এ বদলালেও কোড ভাঙবে না।
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="posts",  # উল্টো দিকের নাম: user.posts.all() → ঐ ইউজারের সব পোস্ট
        verbose_name="লেখক",
    )
    # SET_NULL: ক্যাটাগরি মুছে গেলে পোস্ট থাকবে, শুধু category=None হবে।
    # SET_NULL দিলে null=True বাধ্যতামূলক।
    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,            # ফর্মে ক্যাটাগরি ছাড়াও সেভ করা যাবে
        related_name="posts",  # category.posts.all()
        verbose_name="ক্যাটাগরি",
    )
    # ManyToManyField → Django মাঝে blog_post_tags join টেবিল নিজে বানায়।
    # post.tags.add(tag) / post.tags.all() দিয়ে ব্যবহার হয়।
    tags = models.ManyToManyField(Tag, blank=True, related_name="posts", verbose_name="ট্যাগ")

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


    # ── সাধারণ ফিল্ড ─────────────────────────────────────────
    title = models.CharField(max_length=200, verbose_name="শিরোনাম")
    # slug ইউনিক — URL-এ আইডির বদলে পড়ার-উপযোগী ঠিকানা: /post/my-first-post/
    slug = models.SlugField(unique=True, allow_unicode=True, blank=True)
    body = models.TextField(verbose_name="মূল লেখা")  # দৈর্ঘ্য-সীমাহীন টেক্সট
    # ImageField: ফাইল MEDIA_ROOT/covers/-এ সেভ হয়, DB-তে শুধু পাথ থাকে। Pillow লাগে।
    cover = models.ImageField(upload_to="covers/", blank=True, verbose_name="কভার ছবি")
    status = models.CharField(
        max_length=10, choices=Status.choices, default=Status.DRAFT, verbose_name="অবস্থা"
    )
    views_count = models.PositiveIntegerField(default=0)  # F() এক্সপ্রেশন দিয়ে বাড়াব

    # ── টাইমস্ট্যাম্প ─────────────────────────────────────────
    created_at = models.DateTimeField(auto_now_add=True)  # INSERT-এর সময় একবার সেট, পরে বদলায় না
    updated_at = models.DateTimeField(auto_now=True)      # প্রতিবার save()-এ এখনকার সময় সেট

    # ── কাস্টম ম্যানেজার ──────────────────────────────────────
    # as_manager() → Post.objects.published() চেইন করা যায়:
    # Post.objects.published().filter(...) ইত্যাদি
    objects = PostQuerySet.as_manager()

    class Meta:
        ordering = ["-created_at"]  # ডিফল্ট: নতুন পোস্ট আগে (- = DESC)
        indexes = [
            # status + created_at একসাথে ইনডেক্স — "প্রকাশিত পোস্ট তারিখ অনুসারে" কুয়েরি দ্রুত হয়
            models.Index(fields=["status", "-created_at"]),
        ]

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        # save() override: slug খালি থাকলে টাইটেল থেকে অটো বানাও।
        # slugify("আমার প্রথম পোস্ট!") → URL-নিরাপদ স্ট্রিং (allow_unicode বাংলা রাখে)
        if not self.slug:
            base = slugify(self.title, allow_unicode=True) or "post"
            slug = base
            n = 1
            # একই slug থাকলে -2, -3... জুড়ে ইউনিক করো
            while Post.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                n += 1
                slug = f"{base}-{n}"
            self.slug = slug
        super().save(*args, **kwargs)  # আসল INSERT/UPDATE এখানে হয় — super কল ভুলবেন না!
        '''
        কেন .exclude(pk=self.pk) দেওয়া হয়েছে? পোস্ট এডিট (update) করার সময় নিজেকেই (নিজের pk বা id-কে) চেক থেকে বাদ দেওয়ার জন্য।

        না দিলে কী হবে? ধরো একটা পোস্ট আগে থেকেই ডাটাবেসে আছে (pk=5, slug="learn-django")। তুমি শুধু এর লেখা (body) এডিট করে আবার save() করলে:

        .exclude(pk=self.pk) না থাকলে: কুয়েরি নিজের পুরোনো রো (pk=5)-কেই খুঁজে পাবে এবং ভাববে "learn-django" slug-টা অন্য কারো দখলে আছে! ফলে অকারণেই slug বদলে "learn-django-2" হয়ে যাবে।
        .exclude(pk=self.pk) থাকলে: Django শুধু অন্য পোস্টগুলোর সাথে মিলাবে, নিজেরটা বাদ দেবে।

        (নতুন পোস্ট তৈরির সময় self.pk থাকে None, তাই তখন সব পোস্টের সাথেই চেক হয়।)
        '''

    def get_absolute_url(self):
        # অবজেক্টের "ক্যানোনিকাল URL"। CreateView/UpdateView সেভের পর
        # অটো এখানে redirect করে; টেমপ্লেটে {{ post.get_absolute_url }}-ও চলে।
        return reverse("blog:post_detail", kwargs={"slug": self.slug})
        '''
        what does 'blog:post_detail' means:

                blog → app_name = "blog" (অ্যাপের নাম / namespace)
                post_detail → ওই URL-এর name="post_detail" (URL-এর ডাকনাম)
        '''
        '''
        why we use reverse():
        reverse() ব্যবহার করা বাধ্যতামূলক না — চাইলে তুমি সরাসরি এভাবেও লিখতে পারতে:

            return f"/post/{self.slug}/"

            তবে reverse() ব্যবহার করি কেন?

            কারণ URL hardcode না করার জন্য। ভবিষ্যতে যদি urls.py-তে "post/<slug:slug>/" বদলে "article/<slug:slug>/" করো:
            
            reverse("blog:post_detail", ...) দিলে কোড ভাঙবে না, অটো নতুন URL নেবে।

            
            কিন্তু f"/post/{self.slug}/" লিখে রাখলে সব জায়গায় 404 Error আসবে যদি না article বসাই এখানে 
        '''

class Comment(models.Model):
    """পোস্টের কমেন্ট — reverse FK-র উদাহরণ (post.comments.all())।"""

    post = models.ForeignKey(
        Post,
        on_delete=models.CASCADE,   # পোস্ট মুছলে কমেন্টও মুছবে
        related_name="comments",    # post.comments.all() — ডিফল্ট হতো comment_set
    )
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    body = models.TextField(verbose_name="মন্তব্য")
    # মডারেশন ফ্ল্যাগ: admin থেকে approve করার আগে কমেন্ট লুকানো রাখা যায়
    active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["created_at"]  # পুরোনো কমেন্ট আগে

    def __str__(self):
        # লম্বা কমেন্ট হলে প্রথম ৫০ অক্ষর দেখাই
        return f"{self.author} → {self.body[:50]}"
