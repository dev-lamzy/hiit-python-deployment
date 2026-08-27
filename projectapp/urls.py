from projectapp import views
from django.urls import path


urlpatterns = [
    path("", views.home, name="home"),
    path("about/", views.about, name="about"),
    path("profile/", views.profile, name="profile"),
    path("posts/", views.posts, name="posts"),
    path("posts/add", views.add_post, name="add_posts"),
    path("posts/<str:pk>/edit", views.edit_post, name="edit_post"),
    path("posts/<str:pk>/", views.post, name="post"),

#this is for the user form created for the USER FORM
    path("user_form", views.display_form, name = "user_form"),
    path("user_create", views.create_user, name = "create_user"),
    path("user_custom_create", views.custom_create_user, name = "custom_create_user"),
    path("user_submit", views.submit_form, name = "submit_form"),
    path("student_form", views.student_form, name = "student_form"),
    path("login", views.login, name = "login"),
    path("logout", views.logout, name = "logout"),
    
]

