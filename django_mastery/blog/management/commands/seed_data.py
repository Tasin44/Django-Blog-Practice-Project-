"""কাস্টম ম্যানেজমেন্ট কমান্ড — ডেমো ডেটা দিয়ে প্রজেক্ট ভরে দেয়।

চালানো: python manage.py seed_data
ফোল্ডার স্ট্রাকচার বাধ্যতামূলক: <app>/management/commands/<নাম>.py
cron job, ডেটা ইমপোর্ট, ব্যাচ প্রসেসিং — সবই এই প্যাটার্নে লেখা হয়।
"""
from django.contrib.auth.models import User
from django.core.management.base import BaseCommand

from blog.models import Category, Comment, Post, Tag


class Command(BaseCommand):
    help = "ডেমো ইউজার, ক্যাটাগরি, ট্যাগ, পোস্ট ও কমেন্ট তৈরি করে"

    def add_arguments(self, parser):
        # CLI আর্গুমেন্ট ডেফিনিশন: --posts 20 দিলে ২০টি পোস্ট হবে
        parser.add_argument("--posts", type=int, default=12, help="কয়টি পোস্ট তৈরি হবে")

    def handle(self, *args, **options):
        # ── ইউজার ──────────────────────────────────────────
        # create_superuser: is_staff+is_superuser=True, পাসওয়ার্ড হ্যাশ হয়ে সেভ হয়
        if not User.objects.filter(username="admin").exists():
            User.objects.create_superuser("admin", "admin@example.com", "Admin1234!")
            self.stdout.write("superuser তৈরি: admin / Admin1234!")

        # create_user: সাধারণ ইউজার (admin-এ ঢুকতে পারে না)
        rahim, _ = User.objects.get_or_create(
            username="rahim", defaults={"email": "rahim@example.com"}
        )
        rahim.set_password("Test1234!")  # set_password হ্যাশ করে; সরাসরি password= দিলে plain সেভ হতো!
        rahim.save()

        # ── ক্যাটাগরি ও ট্যাগ ───────────────────────────────
        # get_or_create → (object, created_bool); বার বার চালালেও ডুপ্লিকেট হবে না (idempotent)
        tech, _ = Category.objects.get_or_create(name="প্রযুক্তি", defaults={"slug": "tech"})
        life, _ = Category.objects.get_or_create(name="জীবনযাপন", defaults={"slug": "life"})
        tags = [Tag.objects.get_or_create(name=n)[0] for n in ["django", "python", "টিপস"]]

        # ── পোস্ট ──────────────────────────────────────────
        count = options["posts"]
        for i in range(1, count + 1):
            # প্রতি ৩টির ২টি প্রকাশিত, বাকি খসড়া — ফিল্টার/প্যাজিনেশন টেস্ট করার মতো বৈচিত্র্য
            status = Post.Status.DRAFT if i % 3 == 0 else Post.Status.PUBLISHED
            post, created = Post.objects.get_or_create(
                title=f"ডেমো পোস্ট {i}: Django শেখার গল্প",
                defaults={
                    "author": rahim if i % 2 else User.objects.get(username="admin"),
                    "category": tech if i % 2 else life,
                    "body": (
                        "Django শেখা শুরু হলো MVT ধারণা দিয়ে। Model ডেটা রাখে, "
                        "View লজিক চালায়, Template দেখায়।\n\n"
                        "DRF জানা থাকলে অর্ধেক কাজ already জানা — শুধু JSON-এর বদলে "
                        "HTML আর Serializer-এর বদলে Form ভাবলেই হলো। " * 3
                    ),
                    "status": status,
                },
            )
            if created:
                post.tags.add(*tags[: (i % 3) + 1])  # M2M: save হওয়ার পরেই add করা যায়
                Comment.objects.create(
                    post=post, author=rahim, body=f"চমৎকার পোস্ট #{i}! চালিয়ে যান।"
                )

        # style.SUCCESS সবুজ রঙে আউটপুট দেখায়
        self.stdout.write(self.style.SUCCESS(f"সম্পন্ন! মোট পোস্ট: {Post.objects.count()}"))
