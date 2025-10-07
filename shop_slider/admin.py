from django.contrib import admin
from .models import ProductSlider


# Register your models here.
@admin.register(ProductSlider)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['id', 'title', 'timestamp', 'active']
    ordering = ['-timestamp']
    list_filter = ['active', 'timestamp', 'title']
    search_fields = ['id', 'title', 'description']
    # raw_id_fields = ['store']
    date_hierarchy = 'timestamp'
    # prepopulated_fields = {"slug": ["title"]}
    list_editable = ['active']
    list_display_links = ['title']
    # filter_horizontal = ['category']
