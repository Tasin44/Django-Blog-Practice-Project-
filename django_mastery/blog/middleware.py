"""কাস্টম Middleware — প্রতিটি request/response-এর পথে বসা প্রসেসিং স্তর।

চেইন: SecurityMiddleware → Session → ... → আমাদেরটা → View
request যাওয়ার সময় উপরের কোড, response ফেরার সময় নিচের কোড চলে।
সক্রিয় করতে settings.MIDDLEWARE-এ পাথ যোগ করা হয়েছে।
"""
import time


class RequestTimingMiddleware:
    def __init__(self, get_response):
        # get_response = চেইনের পরের ধাপ (শেষে ভিউ)।
        # __init__ সার্ভার চালুতে একবারই চলে — ভারী সেটআপ এখানে রাখা যায়।
        self.get_response = get_response

    def __call__(self, request):
        # ── ভিউ চলার আগে (request phase) ──
        start = time.monotonic()  # monotonic ঘড়ি — সিস্টেম সময় বদলালেও এলোমেলো হয় না

        response = self.get_response(request)  # বাকি middleware + view এখানে চলে

        # ── ভিউ চলার পরে (response phase) ──
        duration = time.monotonic() - start
        # কাস্টম হেডার: ব্রাউজারের DevTools → Network-এ প্রতি পেজের সময় দেখা যাবে
        response["X-Request-Duration"] = f"{duration:.4f}s"
        return response
