from django.contrib import admin
from .models import Category, Product

admin.site.register(Category)
admin.site.register(Product)


class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'created_at')
    search_fields = ('name',)

class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'quantity', 'price', 'created_at')
    list_filter = ('category',)
    search_fields = ('name',)

