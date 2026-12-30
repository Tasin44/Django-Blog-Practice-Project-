"""কাস্টম Path Converter — নিজের URL প্যাটার্ন টাইপ বানানো।

সমস্যা: বিল্ট-ইন <slug:...> converter শুধু ASCII [-a-zA-Z0-9_] ম্যাচ করে।
আমাদের মডেলে allow_unicode=True দিয়ে বাংলা slug বানাচ্ছি — তাই বাংলা ম্যাচ
করতে পারে এমন converter দরকার। urls.py-তে রেজিস্টার করে <uslug:slug> লিখি।
"""


class UnicodeSlugConverter:
    # regex: \w Python-এ Unicode-aware — বাংলা অক্ষর/সংখ্যাও ম্যাচ করে; হাইফেনও নিই
    regex = r"[-\w]+"

    def to_python(self, value):
        # URL-এর স্ট্রিং → ভিউতে যা আর্গুমেন্ট হবে (এখানে স্ট্রিং-ই থাকছে)
        return value

    def to_url(self, value):
        # reverse() করার সময় ভ্যালু → URL স্ট্রিং
        return value
