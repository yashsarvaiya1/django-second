from . import views
from django.urls import path

urlpatterns = [
    path("", views.health, name="health-check"),
    path("sum/",views.sum,name="sum"),
    path("create-user/",views.add_user,name="create-user"),
    path("fetch-users/", views.fetch_users, name="fetch-users"),
    path("fetch-user/<str:id>/", views.fetch_user, name="fetch-user"),
    path("upate-user/<str:user_id>/", views.upate_user, name="upate-user"),
    path("delete-user/<str:user_id>/", views.delete_user, name="delete-user"),
]

