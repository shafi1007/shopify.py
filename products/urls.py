from django.urls import path
from . import views

urlpatterns = [
    # Main website
    path("", views.product_list, name="product_list"),

    # Product details
    path("product/<int:product_id>/", views.product_detail, name="product_detail"),

    # Excel upload page
    path("upload/", views.upload_products, name="upload_products"),
]