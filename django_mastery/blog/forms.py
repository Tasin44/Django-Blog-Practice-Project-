"""Forms — DRF Serializer-এর HTML-জগতের প্রতিরূপ।

কাজ দুটো: (১) ইনপুট ভ্যালিডেট করা  (২) HTML ইনপুট রেন্ডার করা।
ModelForm মডেল থেকে ফিল্ড+ভ্যালিডেশন অটো বানায় (ModelSerializer-এর মতো)।
"""
from django import forms

from .models import Comment, Post


class PostForm(forms.ModelForm):
    """পোস্ট তৈরি/এডিটের ফর্ম — CreateView/UpdateView এটাই ব্যবহার করে।"""

    class Meta:
        model = Post

        # কোন কোন ফিল্ড ফর্মে থাকবে (ModelSerializer.Meta.fields-এর মতো)।
        # author বাদ — ভিউতে request.user থেকে সেট হয়, ইউজার যেন অন্যের নামে পোস্ট না করে,for security!
        # slug বাদ — Post.save() নিজেই title থেকে slug বানায়।
        fields = ["title", "category", "tags", "body", "cover", "status"]

        labels = {#HTML-এ ইনপুট বক্সের ওপরে কী লেখা দেখাবে (যেমন title-এর বদলে "শিরোনাম")
            "title": "শিরোনাম",
            "category": "ক্যাটাগরি",
            "tags": "ট্যাগ",
            "body": "মূল লেখা",
            "cover": "কভার ছবি",
            "status": "অবস্থা",
        }


        # widget = ফিল্ডটা HTML-এ কেমন দেখাবে। attrs দিয়ে CSS ক্লাস/অ্যাট্রিবিউট দেওয়া হয়।
        widgets = {
            "body": forms.Textarea(attrs={"rows": 10, "class": "input", "placeholder": "এখানে লিখুন..."}),
            "title": forms.TextInput(attrs={"class": "input"}),
            # M2M-এ ডিফল্ট multiple-select; CheckboxSelectMultiple দিলে চেকবক্স হয়
            "tags": forms.CheckboxSelectMultiple(),
        }


    #ভ্যালিডেশন (দুই ধাপ):
    def clean_title(self):
        # ফিল্ড-লেভেল ভ্যালিডেশন — DRF-এর validate_title() হুবহু একই ধারণা।
        # cleaned_data = ভ্যালিডেট + সঠিক টাইপে রূপান্তরিত ডেটা
        title = self.cleaned_data["title"]
        if len(title) < 5:
            raise forms.ValidationError("শিরোনাম কমপক্ষে ৫ অক্ষরের হতে হবে।")
        return title  # পরিষ্কার মান ফেরত দিতেই হবে
    '''
    ১. self.cleaned_data কোথা থেকে আসছে?

    এটা তুমি নিজে বানাওনি—Django-র ModelForm (প্যারেন্ট ক্লাস) নিজেই বানিয়ে দেয়।

    যখন তুমি view-তে form.is_valid() কল করো, Django প্রথমে প্রতিটা ফিল্ডের বেসিক নিয়ম (যেমন: খালি কি না, max_length ঠিক আছে কি না) চেক করে সঠিক ডেটাগুলো self.cleaned_data নামের dictionary-তে রাখে—তারপর তোমার clean_title() কল করে।
    '''


    
    def clean(self):
        # অবজেক্ট-লেভেল ভ্যালিডেশন — একাধিক ফিল্ড মিলিয়ে নিয়ম (DRF-এর validate())
        cleaned = super().clean()
        if cleaned.get("status") == Post.Status.PUBLISHED and not cleaned.get("body"):
            # এখানে raise করলে form.non_field_errors-এ দেখায়
            raise forms.ValidationError("খালি লেখা প্রকাশ করা যাবে না।")
        return cleaned
    '''
    ২. super().clean() কেন ব্যবহার করছি?

    কারণ প্যারেন্ট ক্লাস (ModelForm)-এর নিজেরও একটা clean() মেথড আছে, যেটা মডেলের গুরুত্বপূর্ণ চেকগুলো (যেমন: unique বা ডেটাবেস কনস্ট্রেইন্ট) করে এবং পুরো cleaned_data dictionary-টা ফেরত দেয়।

    super().clean() কল না করলে প্যারেন্ট ক্লাসের সেই চেকগুলো বাদ পড়ে যেত—আর তুমি cleaned dictionary-টাও পেতে না।
    '''


class CommentForm(forms.ModelForm):
    """কমেন্টের ফর্ম — শুধু body ফিল্ড; post/author ভিউ সেট করে।"""

    class Meta:
        model = Comment
        fields = ["body"]
        labels = {"body": "আপনার মন্তব্য"}
        widgets = {
            "body": forms.Textarea(attrs={"rows": 3, "class": "input", "placeholder": "মন্তব্য লিখুন..."}),
        }
