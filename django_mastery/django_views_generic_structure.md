# Django Views — Generic Structure & Step-by-Step Guide

## Traditional Django vs JS `fetch()` / API (DRF)

- **Traditional Django (HTML Template + Form):**  
  ব্রাউজারের HTML `<form>` শুধু `GET` এবং `POST` পাঠাতে পারে। তাই এখানে Create, Update, Delete—সবই `POST` দিয়ে হয় (আলাদা URL দিয়ে বোঝানো হয় কোনটা edit আর কোনটা delete)।

- **JS `fetch()` / API (বা DRF):**  
  এখানে `GET`, `POST`, `PUT`, `PATCH`, `DELETE` সব মেথড সরাসরি আসে।

### Traditional Django Request Flow

```text
Browser (User visits /tasks/ or submits a form)
    ↓django_views_generic_structuredjango_views_generic_structure
urls.py     → Finds which view should handle the URL
    ↓
views.py    → Controls the request and response
    ↓
models.py   → Database operations
    ↓
forms.py    → Input and validation
    ↓
templates/  → HTML pages displayed to the user
    ↓
HTML Response → Browser
```

---

## ১. যেকোনো View-এর ৪-ধাপের মাস্টার ফর্মুলা

তুমি FBV লেখো বা CBV, ভেতরে সবসময় এই **৪টি ধাপই** ঘটে:

1. **Input নেওয়া:** URL থেকে (`slug`/`id`), সার্চ বার থেকে (`request.GET`), অথবা সাবমিট করা ডেটা থেকে (`request.POST` / `request.FILES`)।
2. **DB থেকে ডেটা আনা / চেক করা:** অবজেক্ট আছে কি না (`get_object_or_404`) বা ইউজারের পারমিশন আছে কি না।
3. **Action / Validation:** ফর্ম ভ্যালিড হলে DB-তে `save()` বা `delete()` করা।
4. **Response দেওয়া:**
   - ডেটা দেখাতে হলে → `render(request, "template.html", context)`
   - ডেটা সেভ/আপডেট/ডিলিট সফল হলে → `redirect("...")` *(যাতে পেজ রিফ্রেশ দিলে ডাবল সাবমিট না হয়)*

---

## ২. স্টাইল A: Function-Based View (FBV) লেখার কঙ্কাল

নিজে কাস্টম লজিক লিখতে চাইলে এই **২টি প্যাটার্ন** জানলেই ১০০% কাজ শেষ:

### প্যাটার্ন ১: শুধু ডেটা দেখানো (`GET` — যেমন লিস্ট বা ডিটেইল পেজ)

তোমার `views.py`-এর `post_list`-এর মতো:

```python
def my_read_view(request, slug=None):
    # ধাপ ১: Query param নাও (যদি সার্চ/ফিল্টার থাকে)
    q = request.GET.get("q", "")

    # ধাপ ২: DB থেকে ডেটা আনো
    items = Post.objects.filter(status="published")
    if q:
        items = items.filter(title__icontains=q)

    # ধাপ ৩ ও ৪: context বানিয়ে HTML রেন্ডার করো
    context = {"items": items, "query": q}
    return render(request, "blog/my_template.html", context)
```

#### Question: What does `request.GET.get` mean?

- **প্রথম `GET` (`request.GET`):** এটা একটা **dictionary**, যেখানে URL-এর `?` এর পরের সব ডেটা থাকে।  
  যেমন: `/posts/?q=django` হলে `request.GET` মানে `{"q": "django"}`।
- **দ্বিতীয় `get` (`.get("q", "")`):** এটা Python dictionary-র মেথড। এটি dictionary থেকে `"q"` key-এর মান (value) বের করে আনে। যদি URL-এ `q` না থাকে, তাহলে error না দিয়ে ডিফল্ট হিসেবে খালি স্ট্রিং `""` দেয়।

#### `context` কী এবং কেন ব্যবহার হয়?

- `context` হলো একটা সাধারণ **Python dictionary**, যেটা দিয়ে **View (Python) থেকে Template (HTML)-এ ডেটা পাঠানো হয়**।
- `context = {"items": items, "query": q}` মানে হলো HTML ফাইলের ভেতরে তুমি `{{ items }}` এবং `{{ query }}` নামে এই ডেটাগুলো ব্যবহার করতে পারবে।

#### এর কি কোনো বিকল্প আছে, নাকি সবসময় দিতেই হয়?

- **`context` নামটা বাধ্যতামূলক না:** তুমি চাইলে আলাদা ভেরিয়েবল না বানিয়ে সরাসরি `render()`-এর ভেতরেই dict দিতে পারো:

```python
return render(request, "blog/my_template.html", {"items": items, "query": q})
```

- **সব `GET` view-তে লাগে না:** পেজটা যদি স্ট্যাটিক হয় (যেমন `About` পেজ, যেখানে ডাটাবেস থেকে কোনো ডেটা পাঠাতে হয় না), তাহলে `context` ছাড়াই লেখা যায়:

```python
return render(request, "blog/about.html")
```

---

### প্যাটার্ন ২: ডেটা নেওয়া ও বদলানো (`GET` + `POST` — Create / Update)

তোমার `views.py`-এর `comment_add`-এর মতো:

```python
@login_required  # লগইন না থাকলে ইউজারকে আগে লগইন পেজে পাঠিয়ে দেবে।
def post_create_or_edit(request, slug=None):
    # Update হলে পুরোনো অবজেক্ট (ডাটাবেস থেকে সেই পোস্টটা) আনো, Create হলে None
    post = get_object_or_404(Post, slug=slug) if slug else None

    if request.method == "POST":
        # ধাপ ১: ইউজারের পাঠানো ডেটা ফর্মে ঢোকাও (Update হলে instance=post দাও)
        form = PostForm(request.POST, request.FILES, instance=post)

        # ধাপ ২ ও ৩: ভ্যালিডেট ও সেভ করো
        if form.is_valid():
            obj = form.save(commit=False)   # DB-তে সেভ করার আগে থামাও
            obj.author = request.user       # যে ফিল্ড ফর্মে ছিল না তা বসাও
            obj.save()                      # এবার DB-তে সেভ করো
            form.save_m2m()                 # ManyToMany (যেমন tags) থাকলে এটা লাগে
            return redirect(obj.get_absolute_url())  # ধাপ ৪: সফল হলে redirect!
    else:
        # GET রিকোয়েস্ট: খালি ফর্ম (অথবা Update হলে আগের ডেটাসহ ফর্ম) দেখাও
        form = PostForm(instance=post)

    return render(request, "blog/post_form.html", {"form": form})
```

#### অংশ ২: `post_create_or_edit` View — লাইন বাই লাইন

একই ফাংশন ২টা কাজ করে:
- **নতুন পোস্ট তৈরি (Create):** URL-এ `slug` নেই → `slug=None`
- **পুরোনো পোস্ট এডিট (Update):** URL-এ `slug` আছে → `slug="learn-django"`

এবার ধাপে ধাপে দেখো আসলে কী ঘটে:

```python
@login_required
def post_create_or_edit(request, slug=None):
```
- `@login_required`: লগইন না থাকলে ইউজারকে আগে লগইন পেজে পাঠিয়ে দেবে।

```python
    post = get_object_or_404(Post, slug=slug) if slug else None
```
- যদি `slug` থাকে (মানে এডিট করতে এসেছে) → ডাটাবেস থেকে সেই পোস্টটা তুলে আনো।
- যদি `slug` না থাকে (মানে নতুন পোস্ট বানাতে এসেছে) → `post = None`।

##### ঘটনা ১: ইউজার মাত্র পেজটা ওপেন করল (`GET` রিকোয়েস্ট)

যেহেতু সে এখনো "Submit" বাটনে ক্লিক করেনি, তাই `if request.method == "POST":` বাদ দিয়ে কোড সোজা `else:`-এ চলে যাবে:

```python
    else:
        form = PostForm(instance=post)
    return render(request, "blog/post_form.html", {"form": form})
```
- **Create হলে (`post=None`):** একদম খালি ফর্ম HTML-এ দেখাবে।
- **Update হলে (`post=আগের পোস্ট`):** ফর্মের বক্সগুলোতে আগের `title`, `body` ইত্যাদি আগে থেকেই বসানো থাকবে!

##### ঘটনা ২: ইউজার ফর্ম পূরণ করে "Submit" বাটনে ক্লিক করল (`POST` রিকোয়েস্ট)

এবার `if request.method == "POST":` সত্য হবে, আর এক লাইনের পর পরের লাইন এভাবে চলবে:

- **লাইন ১:**
  ```python
  form = PostForm(request.POST, request.FILES, instance=post)
  ```
  - `request.POST`: ইউজার যা লিখেছে (`title`, `body`, `category`, `tags`)।
  - `request.FILES`: ইউজার যে ছবি (`cover`) আপলোড করেছে।
  - `instance=post`: Update হলে কোন পোস্টটার ওপর পরিবর্তন বসবে।

- **লাইন ২:**
  ```python
  if form.is_valid():
  ```
  - এখানে Django অটোমেটিক `forms.py`-এর `clean_title()` আর `clean()` চালায়।
  - সব ঠিক থাকলে ভেতরে ঢুকবে।
  - কোনো ভুল থাকলে (যেমন: `title` ৪ অক্ষরের) ভেতরে ঢুকবে না—সোজা নিচের `return render(...)`-এ গিয়ে এররসহ ফর্মটা আবার দেখাবে।
  - যখন `form.is_valid()` `False` হয়, Django সব এরর মেসেজ ওই `form` অবজেক্টের ভেতরেই (`form.errors`) জমিয়ে রাখে।
  - এরপর `return render(..., {"form": form})` দিয়ে যখন ওই একই `form` HTML-এ পাঠানো হয়, তখন টেমপ্লেট (`{{ form.errors }}` বা `{{ field.errors }}` বা `{{ form.non_field_errors }}`) ভেতর থেকে সেই এররগুলো অটোমেটিক স্ক্রিনে দেখিয়ে দেয়।
  - *(আর সফল হলে তো `if form.is_valid():`-এর ভেতর থেকেই `redirect()` হয়ে যায়, নিচের `return render()` লাইনে আর আসেই না!)*

- **লাইন ৩:**
  ```python
  obj = form.save(commit=False)
  ```
  - কেন `commit=False`? মনে আছে `PostForm`-এ `author` ফিল্ডটা বাদ দিয়েছিলাম?
  - কারণ পরের লাইনে author বের করা হবে; এখনই সরাসরি DB-তে সেভ করলে Error আসবে কারণ `Post` টেবিলে `author` বাধ্যতামূলক!
  - তাই `commit=False` বলে Django-কে থামিয়ে রাখা হলো: *"এখনই DB-তে সেভ করো না, আগে আমাকে অবজেক্টটা হাতে দাও।"*

- **লাইন ৪:**
  ```python
  obj.author = request.user
  ```
  - এখন যে লগইন করা আছে (`request.user`), তাকেই `author` হিসেবে বসিয়ে দেওয়া হলো।

- **লাইন ৫:**
  ```python
  obj.save()
  ```
  - এবার সব ফিল্ড রেডি! আসল `INSERT` বা `UPDATE` এখন ডাটাবেসে হলো।

- **লাইন ৬:**
  ```python
  form.save_m2m()
  ```
  - আগে `commit=False` দিয়ে থামানোর কারণে `tags` (`ManyToManyField`) তখন সেভ হয়নি। তাই `obj.save()`-এর পর `form.save_m2m()` কল করে ট্যাগগুলোও join টেবিলে সেভ করে দেওয়া হয়।

- **লাইন ৭:**
  ```python
  return redirect(obj.get_absolute_url())
  ```
  - সব কাজ শেষ! ইউজারকে এখন ওই পোস্টের ডিটেইল পেজে (`/post/learn-django/`) পাঠিয়ে দেওয়া হলো। এতে ইউজার ব্রাউজার রিফ্রেশ করলেও পোস্টটা দুইবার সেভ হবে না।

#### পুরো ফ্লো এক নজরে

```text
১. পেজ ওপেন (GET)   →  খালি বা পুরোনো ডেটাসহ ফর্ম দেখাও
২. সাবমিট (POST)    →  ফর্মে ডেটা ঢোকাও → is_valid() চেক করো
৩. সব ঠিক থাকলে     →  commit=False → author বসাও → obj.save() → save_m2m() → redirect
৪. ভুল থাকলে        →  এররসহ ফর্মটা আবার দেখাও (render)
```

---

## ৩. যদি `GET`, `POST`, `PUT`, `DELETE` সব মেথড আলাদা হ্যান্ডেল করতে চাও (`View` ক্লাস)

যখন ফর্ম ছাড়া JS `fetch()` বা ছোট JSON endpoint বানাবে, তখন `django.views.View` ব্যবহার করবে—এখানে প্রতিটি HTTP মেথডের নামে আলাদা ফাংশন থাকে:

```python
import json
from django.http import JsonResponse
from django.views import View
from django.shortcuts import get_object_or_404


class PostEndpointView(View):
    def get(self, request, slug):
        post = get_object_or_404(Post, slug=slug)
        return JsonResponse({"title": post.title, "body": post.body})

    def put(self, request, slug):
        post = get_object_or_404(Post, slug=slug)
        data = json.loads(request.body)  # PUT/PATCH ডেটা request.body-তে আসে
        post.title = data.get("title", post.title)
        post.save()
        return JsonResponse({"message": "Updated!"})

    def delete(self, request, slug):
        post = get_object_or_404(Post, slug=slug)
        post.delete()
        return JsonResponse({"message": "Deleted!"}, status=204)

    def post(self, request, slug=None):
        data = json.loads(request.body)  # JSON ডেটা নিলাম
        post = Post.objects.create(
            title=data["title"],
            body=data.get("body", ""),
            author=request.user,         # লগইন করা ইউজার
        )
        return JsonResponse(
            {"id": post.id, "slug": post.slug, "message": "Created!"},
            status=201,
        )
```

*(একই ক্লাসে `get`/`put`/`delete`-এ `slug` লাগলেও `post`-এ `slug=None` রাখলে দুটোই একসাথে কাজ করবে—শুধু `urls.py`-তে `POST`-এর জন্য আলাদা একটা রুট `path("api/posts/", PostEndpointView.as_view())` লাগবে।)*

### If we want to add validation in `post()`

```python
    def post(self, request, slug=None):
        try:
            data = json.loads(request.body)
        except json.JSONDecodeError:
            return JsonResponse({"error": "Invalid JSON"}, status=400)

        form = PostForm(data)
        if not form.is_valid():
            return JsonResponse({"errors": form.errors}, status=400)

        post = form.save(commit=False)
        post.author = request.user
        post.save()
        form.save_m2m()

        return JsonResponse(
            {"id": post.id, "slug": post.slug, "message": "Created!"},
            status=201,
        )
```

---

## ৪. স্টাইল B: Django Generic CBV (কম কোডে স্ট্যান্ডার্ড CRUD)

তোমার `views.py`-এ বারবার একই `if request.method == "POST":` না লেখার জন্য Django-র রেডিমেড Generic View ব্যবহার করা হয়েছে।

### কোন কাজে কোনটা নেবে?

| কাজ | Generic View | HTTP Method |
| --- | --- | --- |
| তালিকা দেখাতে | `ListView` | `GET` |
| ১টি আইটেম দেখাতে | `DetailView` | `GET` |
| নতুন বানাতে | `CreateView` | `GET` ফর্ম দেখায় + `POST` সেভ করে |
| এডিট করতে | `UpdateView` | `GET` পুরোনো ডেটাসহ ফর্ম দেখায় + `POST` আপডেট করে |
| ডিলিট করতে | `DeleteView` | `GET` কনফার্ম পেজ দেখায় + `POST` ডিলিট করে |

### Generic CBV লেখার সার্বজনীন কঙ্কাল

*(শুধু যেটুকু বদলানো দরকার সেটুকুই override করবে)*

```python
class MyGenericView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    # ১. বেসিক ৩টি সেটিংস
    model = Post
    form_class = PostForm                  # (ListView/DetailView/DeleteView-তে লাগে না)
    template_name = "blog/post_form.html"
    # success_url = reverse_lazy("blog:post_list")  # get_absolute_url না থাকলে

    # ২. কে অ্যাক্সেস পাবে? (UserPassesTestMixin দিলে)
    def test_func(self):
        return self.get_object().author == self.request.user

    # ৩. কোন ডেটাগুলোর ওপর কাজ করবে? (ফিল্টার করতে চাইলে)
    def get_queryset(self):
        return Post.objects.published()

    # ৪. সেভ হওয়ার ঠিক আগে কিছু যোগ করতে চাইলে
    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)

    # ৫. টেমপ্লেটে বাড়তি ভেরিয়েবল পাঠাতে চাইলে
    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["extra_title"] = "আমার পেজ"
        return ctx
```

> Notice that traditional HTML forms normally submit using `GET` or `POST`, not `PUT` or `PATCH` like DRF.

---

## ৫. Generic CBV Examples (Task App)

### A. `ListView` – Show all tasks

```python
# views.py
from django.views.generic import ListView
from .models import Task


class TaskListView(ListView):
    model = Task
    template_name = "tasks/task_list.html"
    context_object_name = "tasks"
    paginate_by = 20
```

- Django automatically retrieves the records and sends them to the template.
- You don't need to manually write `Task.objects.all()`.

### B. `DetailView` – Show one task

```python
from django.views.generic import DetailView


class TaskDetailView(DetailView):
    model = Task
    template_name = "tasks/task_detail.html"
    context_object_name = "task"
```

URL example: `/tasks/5/`  
Django automatically finds the task whose primary key is `5`.

### C. `CreateView` – Create a task

```python
from django.views.generic import CreateView
from django.urls import reverse_lazy
from .forms import TaskForm


class TaskCreateView(CreateView):
    model = Task
    form_class = TaskForm
    template_name = "tasks/task_form.html"
    success_url = reverse_lazy("task-list")
```

Django automatically:
- Displays an empty form on `GET`.
- Receives submitted data on `POST`.
- Validates the form.
- Saves the object if valid.
- Redirects to `success_url`.

### D. `UpdateView` – Update a task

```python
from django.views.generic import UpdateView


class TaskUpdateView(UpdateView):
    model = Task
    form_class = TaskForm
    template_name = "tasks/task_form.html"
    success_url = reverse_lazy("task-list")
```

- The same template can be used for creating and updating records.
- Django automatically fills the form with the existing object's data.

### E. `DeleteView` – Delete a task

```python
from django.views.generic import DeleteView


class TaskDeleteView(DeleteView):
    model = Task
    template_name = "tasks/task_confirm_delete.html"
    success_url = reverse_lazy("task-list")
```

`DeleteView` displays a confirmation page on `GET` and deletes the record after a `POST` confirmation.

---

## ৬. How do URLs connect with views?

```python
# tasks/urls.py
from django.urls import path
from .views import (
    TaskListView,
    TaskDetailView,
    TaskCreateView,
    TaskUpdateView,
    TaskDeleteView,
)

urlpatterns = [
    path("", TaskListView.as_view(), name="task-list"),
    path("<int:pk>/", TaskDetailView.as_view(), name="task-detail"),
    path("create/", TaskCreateView.as_view(), name="task-create"),
    path("<int:pk>/update/", TaskUpdateView.as_view(), name="task-update"),
    path("<int:pk>/delete/", TaskDeleteView.as_view(), name="task-delete"),
]
```

In your project's main `urls.py`:

```python
path("tasks/", include("tasks.urls")),
```

**Important:** Function-Based Views are called directly, such as `task_create`. Class-Based Views need `.as_view()` to connect them to URLs.
