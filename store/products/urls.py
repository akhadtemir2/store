
from django.urls import path
from products.views import products
from .views import products
app_name = 'products'


urlpatterns = [
   path('', products, name='index' )
]
