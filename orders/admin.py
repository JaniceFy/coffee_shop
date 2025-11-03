from django.contrib import admin
from .models import Order, OrderProduct


class OrderProuctInlineAdmin(admin.TabularInline):
    model = OrderProduct
    extra = 0   #No crear uno extra, solo los que yo cree


class OrderAdmin(admin.ModelAdmin):
    model = Order
    inlines = [OrderProuctInlineAdmin
               ]


admin.site.register(Order, OrderAdmin)