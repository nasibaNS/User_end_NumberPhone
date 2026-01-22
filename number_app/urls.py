from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),

    path("users/", views.user_list, name="user_list"),
    path("users/create/", views.user_create, name="user_create"),
    path("users/<int:pk>/update/", views.user_update, name="user_update"),
    path("users/<int:pk>/delete/", views.user_delete, name="user_delete"),

    path("phones/", views.phone_list, name="phone_list"),
    path("phones/create/", views.phone_create, name="phone_create"),
    path("phones/<int:pk>/update/", views.phone_update, name="phone_update"),
    path("phones/<int:pk>/delete/", views.phone_delete, name="phone_delete"),
]