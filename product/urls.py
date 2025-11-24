from django.urls import path
from . import views

urlpatterns = [
    path("", views.health_check, name="health"),
    path("get-sum/<int:a>,<int:b>/", views.sum, name="sum"),
    path("post-sum/", views.sum_post, name="post-sum"),
    path("create-product/", views.add_product, name="create-prouct"),
    path("fetch-products/", views.fetch_products, name="fetch-products"),
    path("fetch-product/<int:pid>/", views.fetch_prouct, name="fetch-product"),
    path("upate-product/<int:pid>/", views.upate_product, name="upate-product"),
    path("delete-product/<int:pid>/", views.delete_product, name="delete-product"),
    
]
