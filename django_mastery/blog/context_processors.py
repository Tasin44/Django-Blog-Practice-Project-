"""Context Processor — প্রতিটি টেমপ্লেট render-এ অটো-যোগ হওয়া ভেরিয়েবল।

প্রতিটি ভিউতে বার বার {"SITE_NAME": ...} পাঠানোর বদলে এক জায়গায় লিখি।
settings.TEMPLATES[0]["OPTIONS"]["context_processors"]-এ রেজিস্টার করা আছে।
বিল্ট-ইন auth processor-এর কারণেই {{ user }} সব টেমপ্লেটে পাওয়া যায়।
"""
from django.utils import timezone


def site_info(request):
    # এই dict-এর key গুলো এখন থেকে সব টেমপ্লেটে {{ SITE_NAME }} ইত্যাদি হিসেবে পাওয়া যাবে
    return {
        "SITE_NAME": "আমার ব্লগ",
        "CURRENT_YEAR": timezone.now().year,  # ফুটারে কপিরাইট সাল — হার্ডকোড করার দরকার নেই
    }
