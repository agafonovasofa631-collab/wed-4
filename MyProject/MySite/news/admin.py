from django.contrib import admin

from .models import Category, Product
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'slug')
    prepopulated_fields = {'slug': ('title',)}

class ProductAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'category', 'price', 'quantity')
    list_display_links = ('id', 'title')
    list_filter = ('category',)           # Фильтр по категории
    list_editable = ('price', 'quantity') # Редактирование цены в списке
    search_fields = ('title',)

admin.site.register(Category, CategoryAdmin)
admin.site.register(Product, ProductAdmin)


