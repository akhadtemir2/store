from django.contrib import admin

# Register your models here.
from products.models import Products, ProductCategory

admin.site.register(Products)
admin.site.register(ProductCategory)