from django.contrib import admin
from django.urls import path


from .views import PostView,SinglePost,SingleEditPost,SingleDeletePost,CreatePostView,CustomLoginView,CustomLogoutView

from .views import RegisterView

urlpatterns = [
    path("",PostView.as_view(),name="posts"),
    path("post/<int:pk>/",SinglePost.as_view(),name="single-post"),
    path("post/edit/<int:pk>/",SingleEditPost.as_view(),name="edit-post"),
    path("post/delete/<int:pk>/",SingleDeletePost.as_view(),name="delete-post"),
    path('post/create/', CreatePostView.as_view(), name='create-post'),
    
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', CustomLogoutView.as_view(), name='logout'),
]
