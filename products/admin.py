from django.contrib import admin
from .models import Product


# Register your models here.
#Registrar modelo al admin
class ProductAdmin(admin.ModelAdmin): 
    model = Product
    list_display = ('name', 'price')
    search_fields = ['name']

admin.site.register(Product, ProductAdmin)
    