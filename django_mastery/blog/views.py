"""Views — রিকোয়েস্ট আসলে কী হবে, সেই লজিক।

এই ফাইলে দুই স্টাইলই দেখানো হয়েছে:
  • FBV (ফাংশন): post_list, comment_add — request নাও, response ফেরত দাও
  • CBV (ক্লাস): Detail/Create/Update/Delete — DRF-এর generic view-এর HTML সংস্করণ

মনে রাখার ম্যাপিং:

    DRF (API) View	                    Django (Traditional) View

    ListAPIView	                        ListView
    RetrieveAPIView	                    DetailView
    CreateAPIView	                    CreateView
    UpdateAPIView	                    UpdateView
    DestroyAPIView	                    DeleteView
    serializer_class	                form_class
    perform_create()	                form_valid()
    perform_update()	                form_valid()
    permission_classes	                LoginRequiredMixin / UserPassesTestMixin
    queryset	                        queryset / model
    get_queryset()          	        get_queryset()
    get_object()	                    get_object()

Remember the main difference:
    Django CBV: Mainly handles HTML pages using Templates and Forms.
    DRF Views: Handles API requests and returns JSON using Serializers.
"""
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.core.paginator import Paginator
from django.db.models import F, Q
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse_lazy
from django.views.generic import (
    DeleteView,
    DetailView,
    UpdateView,
    CreateView,
)

from .forms import CommentForm, PostForm
from .models import Category, Post


# ═════════════════════════════════════════════════════════════
# ১) Function Based View — হাতে pagination + search
# ═════════════════════════════════════════════════════════════
def post_list(request):
    """হোমপেজ: প্রকাশিত পোস্টের তালিকা, সার্চ ও ক্যাটাগরি ফিল্টারসহ।"""

    # request.GET = URL query params (?q=django&category=tech&page=2)
    # DRF-এর request.query_params-এর সমতুল্য
    query = request.GET.get("q", "").strip()
    category_slug = request.GET.get("category", "")

    # select_related: FK অবজেক্ট (author, category) একই SQL JOIN-এ আনে —
    # টেমপ্লেটে {{ post.author.username }} লিখলে বাড়তি কুয়েরি হয় না (N+1 সমাধান)
    posts = Post.objects.published().select_related("author", "category")

    if category_slug:
        # FK-র ফিল্ড ভেদ করে ফিল্টার (__ দিয়ে JOIN): category-র slug মিলিয়ে
        posts = posts.filter(category__slug=category_slug)

    if query:
        # Q অবজেক্ট দিয়ে OR: টাইটেল অথবা বডিতে সার্চ শব্দ থাকলে
        # icontains = case-insensitive LIKE %query%
        posts = posts.filter(Q(title__icontains=query) | Q(body__icontains=query))

    # Paginator: QuerySet-কে পৃষ্ঠায় ভাগ করে। প্রতি পৃষ্ঠায় ৫টি।
    paginator = Paginator(posts, 5)
    # get_page() নিরাপদ: page=abc বা সীমার বাইরে হলেও error না দিয়ে প্রথম/শেষ পৃষ্ঠা দেয়
    page_obj = paginator.get_page(request.GET.get("page"))

    # context dict-এর key → টেমপ্লেটে {{ ভেরিয়েবল }}
    context = {
        "page_obj": page_obj,
        "query": query,                      # সার্চ বক্সে আগের শব্দ ধরে রাখতে
        "categories": Category.objects.all(),
        "active_category": category_slug,
    }
    # render = টেমপ্লেট + context মিলিয়ে HttpResponse বানায়
    return render(request, "blog/post_list.html", context)


# ═════════════════════════════════════════════════════════════
# ২) DetailView — এক পোস্ট + কমেন্ট ফর্ম একসাথে
# ═════════════════════════════════════════════════════════════
class PostDetailView(DetailView):
    """URL-এর <slug> থেকে অটো পোস্ট খুঁজে আনে (get_object ভেতরে চলে)।"""

    model = Post
    template_name = "blog/post_detail.html"
    context_object_name = "post"  # ডিফল্ট "object"-এর বদলে সুন্দর নাম

    def get_queryset(self):
        # ভিউ-এর ডেটাসেট সীমিত করা: খসড়া যেন URL জানলেও না দেখা যায়।
        # select_related = FK এক কোয়েরিতে; prefetch_related = M2M আলাদা কোয়েরিতে এনে জোড়া লাগায়
        return Post.objects.published().select_related("author", "category").prefetch_related("tags")

    def get_object(self, queryset=None):
        obj = super().get_object(queryset)
        # F() এক্সপ্রেশন: DB-তেই অ্যাটমিক ইনক্রিমেন্ট —
        # obj.views_count += 1; obj.save() করলে দুইজন একসাথে দেখলে গণনা হারাত (race condition)
        Post.objects.filter(pk=obj.pk).update(views_count=F("views_count") + 1)
        return obj

    def get_context_data(self, **kwargs):
        # ডিফল্ট context (post, object, view) নিয়ে বাড়তি ডেটা যোগ
        ctx = super().get_context_data(**kwargs)
        # এই পোস্টের সক্রিয় কমেন্ট (related_name="comments" কাজে লাগছে)
        ctx["comments"] = self.object.comments.filter(active=True).select_related("author")
        ctx["comment_form"] = CommentForm()  # খালি কমেন্ট ফর্ম টেমপ্লেটে দেখাব
        return ctx


# ═════════════════════════════════════════════════════════════
# ৩) কমেন্ট যোগ — FBV + POST/redirect/GET (PRG) প্যাটার্ন
# ═════════════════════════════════════════════════════════════
@login_required  # লগইন না থাকলে settings.LOGIN_URL-এ redirect (DRF permission-এর বদলে)
def comment_add(request, slug):
    post = get_object_or_404(Post.objects.published(), slug=slug)  # না পেলে সুন্দর 404

    if request.method == "POST":
        # POST ডেটা দিয়ে "bound" ফর্ম — is_valid() এখন চেক করা যাবে
        form = CommentForm(request.POST)
        if form.is_valid():
            # commit=False: DB-তে সেভ না করে অবজেক্ট নাও — বাকি ফিল্ড আমরা সেট করব
            comment = form.save(commit=False)
            comment.post = post            # URL থেকে পাওয়া পোস্ট
            comment.author = request.user  # লগইন করা ইউজার (ফর্মে দিইনি — নিরাপত্তা!)
            comment.save()                 # এখন INSERT
            messages.success(request, "আপনার মন্তব্য যুক্ত হয়েছে!")
            # PRG: POST-এর পর redirect → ব্রাউজার রিফ্রেশ করলে ডাবল কমেন্ট হবে না
            return redirect(post.get_absolute_url())
        # ভ্যালিডেশন ফেল করলে নিচে গিয়ে এররসহ ফর্ম আবার দেখাব
    else:
        form = CommentForm()  # GET → খালি ফর্ম

    return render(request, "blog/comment_form.html", {"form": form, "post": post})


# ═════════════════════════════════════════════════════════════
# ৪) CreateView — নতুন পোস্ট (লগইন বাধ্যতামূলক)
# ═════════════════════════════════════════════════════════════
class PostCreateView(LoginRequiredMixin, CreateView):
    model = Post
    form_class = PostForm                    # DRF-এর serializer_class-এর জায়গায় form_class
    template_name = "blog/post_form.html"
    # সেভ সফল হলে model.get_absolute_url()-এ অটো redirect হয়

    def form_valid(self, form):
        # ভ্যালিডেশন পাসের পর, সেভের ঠিক আগে — DRF-এর perform_create() ভাবুন
        form.instance.author = self.request.user  # লেখক = লগইন করা ইউজার
        messages.success(self.request, "পোস্ট সেভ হয়েছে!")
        return super().form_valid(form)      # super-ই সেভ + redirect করে

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["page_heading"] = "নতুন পোস্ট লিখুন"  # একই টেমপ্লেট create/edit দুটোতেই ব্যবহার হয়
        return ctx


# ═════════════════════════════════════════════════════════════
# ৫) UpdateView — এডিট, শুধু লেখক নিজে (object-level permission)
# ═════════════════════════════════════════════════════════════
class PostUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Post
    form_class = PostForm
    template_name = "blog/post_form.html"

    def test_func(self):
        # UserPassesTestMixin এই মেথড চালায়: True → ঢুকতে দেয়, False → 403।
        # DRF-এর কাস্টম BasePermission-এর has_object_permission-এর মতো
        return self.get_object().author == self.request.user

    def form_valid(self, form):
        messages.success(self.request, "পোস্ট আপডেট হয়েছে!")
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["page_heading"] = "পোস্ট এডিট করুন"
        return ctx


# ═════════════════════════════════════════════════════════════
# ৬) DeleteView — কনফার্ম পেজসহ ডিলিট
# ═════════════════════════════════════════════════════════════
class PostDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Post
    template_name = "blog/post_confirm_delete.html"
    # reverse_lazy: URLconf লোড হওয়ার আগেই ক্লাস ডেফিনিশন চলে, তাই lazy ভার্সন লাগে
    success_url = reverse_lazy("blog:post_list")

    def test_func(self):
        return self.get_object().author == self.request.user  # শুধু লেখক মুছতে পারবে

    def form_valid(self, form):
        # DeleteView-তে form_valid মানেই ডিলিট নিশ্চিত (POST এসেছে)
        messages.success(self.request, "পোস্ট মুছে ফেলা হয়েছে।")
        return super().form_valid(form)


# ═════════════════════════════════════════════════════════════
# ৭) ছোট FBV — সাধারণ স্ট্যাটিক পেজ
# ═════════════════════════════════════════════════════════════
def about(request):
    # শুধু টেমপ্লেট দেখাতে হলে context ছাড়াও render চলে
    return render(request, "blog/about.html")
