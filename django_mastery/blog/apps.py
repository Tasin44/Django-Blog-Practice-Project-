"""AppConfig — app-এর মেটাডেটা ও স্টার্টআপ হুক।

Django চালু হওয়ার সময় প্রতিটি app-এর AppConfig.ready() একবার চলে।
signal রেজিস্টার করার মতো "একবারই করতে হবে" কাজ এখানে রাখা হয়।
"""
from django.apps import AppConfig


class BlogConfig(AppConfig):
    # নতুন মডেলের PK-তে BigAutoField ব্যবহার হবে
    default_auto_field = "django.db.models.BigAutoField"
    # app-এর Python পাথ — settings.INSTALLED_APPS-এ "blog.apps.BlogConfig" লেখা আছে
    name = "blog"
    # admin/ফর্মে দেখানো নাম
    verbose_name = "ব্লগ"

    def ready(self):
        # এই app-এ signal লাগলে এখানে import করতাম (accounts/app.py-তে উদাহরণ আছে)
        pass
