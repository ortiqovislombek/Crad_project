from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.views.generic import CreateView, ListView, DetailView, UpdateView, DeleteView
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator

from .models import Post


# 📌 Postlar ro‘yxati
@method_decorator(login_required, name='dispatch')
class PostView(ListView):
    model = Post
    template_name = "blog/index.html"
    context_object_name = "posts"
    ordering = "-create_at"

    def get_queryset(self):
        return Post.objects.filter(author=self.request.user)


# 📌 Yagona post
@method_decorator(login_required, name='dispatch')
class SinglePost(DetailView):
    model = Post
    template_name = "blog/detail.html"
    context_object_name = "post"


# 📌 Post yaratish
@method_decorator(login_required, name='dispatch')
class CreatePostView(CreateView):
    model = Post
    fields = ['title', 'desc', 'image']
    template_name = 'blog/create.html'
    success_url = reverse_lazy('posts')

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)


# 📌 Postni tahrirlash
@method_decorator(login_required, name='dispatch')
class SingleEditPost(UpdateView):
    model = Post
    fields = ['title', 'desc', 'image']
    template_name = 'blog/edit.html'
    context_object_name = 'post'
    success_url = reverse_lazy('posts')


# 📌 Postni o‘chirish
@method_decorator(login_required, name='dispatch')
class SingleDeletePost(DeleteView):
    model = Post
    template_name = 'blog/delete.html'
    context_object_name = 'post'
    success_url = reverse_lazy('posts')


from .forms import CustomUserCreationForm

class RegisterView(CreateView):
    template_name = 'blog/register.html'
    form_class = CustomUserCreationForm
    success_url = reverse_lazy('login')



# 📌 Login view
class CustomLoginView(LoginView):
    template_name = 'blog/login.html'


# 📌 Logout view
class CustomLogoutView(LogoutView):
    next_page = 'login'
