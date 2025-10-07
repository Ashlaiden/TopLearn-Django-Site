from django.contrib import admin
from .models import ProductCategory, GroupCategory


# Register your models here.
@admin.register(GroupCategory)
class GroupCategoryAdmin(admin.ModelAdmin):
    list_display = ['id', 'title', 'name']
    ordering = ['-title']
    # list_filter = ['active', 'timestamp']
    search_fields = ['id', 'title']
    # raw_id_fields = ['product']
    # date_hierarchy = 'timestamp'
    prepopulated_fields = {"name": ["title"]}
    # list_editable = ['active']
    list_display_links = ['title']

    # filter_horizontal = ['product_category']
    # filter_vertical = ('product',)


@admin.register(ProductCategory)
class ProductCategoryAdmin(admin.ModelAdmin):
    list_display = ['id', 'title', 'name']
    ordering = ['-title']
    # list_filter = ['active', 'timestamp']
    search_fields = ['id', 'title']
    # raw_id_fields = ['product']
    # date_hierarchy = 'timestamp'
    prepopulated_fields = {"name": ["title"]}
    # list_editable = ['active']
    list_display_links = ['title']

    # filter_horizontal = ['group_category']
    # filter_vertical = ('product',)



