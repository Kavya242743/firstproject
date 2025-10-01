from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.db.models import Q

from .models import Post, Profile
from .forms import RegisterForm, PostForm  # we’ll create forms.py for these


# ------------------------------
# 1. Homepage = List + Search
# ------------------------------
def post_list(request):
    query = request.GET.get('q')  # 'q' comes from ?q= in search bar
    if query:
        posts = Post.objects.filter(
            Q(title__icontains=query) | Q(content__icontains=query)
        )
    else:
        posts = Post.objects.all()
    return render(request, 'my_app/post_list.html', {'posts': posts})


# ------------------------------
# 2. Post Detail (single post)
# ------------------------------
def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)
    return render(request, 'my_app/post_detail.html', {'post': post})


# ------------------------------
# 3. Post Create (only logged in)
# ------------------------------
@login_required
def post_create(request):
    if request.method == "POST":
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            return redirect('post-detail', pk=post.pk)
    else:
        form = PostForm()
    return render(request, 'my_app/post_form.html', {'form': form})


# ------------------------------
# 4. Post Edit
# ------------------------------
@login_required
def post_edit(request, pk):
    post = get_object_or_404(Post, pk=pk, author=request.user)  # only author can edit
    if request.method == "POST":
        form = PostForm(request.POST, request.FILES, instance=post)
        if form.is_valid():
            form.save()
            return redirect('post-detail', pk=post.pk)
    else:
        form = PostForm(instance=post)
    return render(request, 'my_app/post_form.html', {'form': form})


# ------------------------------
# 5. Post Delete
# ------------------------------
@login_required
def post_delete(request, pk):
    post = get_object_or_404(Post, pk=pk, author=request.user)
    if request.method == "POST":
        post.delete()
        return redirect('home')
    return render(request, 'my_app/post_confirm_delete.html', {'post': post})


# ------------------------------
# 6. User Registration
# ------------------------------
def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)  # auto login after register
            return redirect('profile')
    else:
        form = RegisterForm()
    return render(request, 'my_app/register.html', {'form': form})


# ------------------------------
# 7. User Profile
# ------------------------------
@login_required
def profile(request):
    profile = get_object_or_404(Profile, user=request.user)
    return render(request, 'my_app/profile.html', {'profile': profile})


from django.shortcuts import render

# Create your views here.
