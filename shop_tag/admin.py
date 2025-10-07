from django.contrib import admin
from .models import Tag


# Register your models here.
@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ['id', 'title', 'timestamp', 'active', 'products']
    ordering = ['-timestamp', 'title']
    list_filter = ['active', 'timestamp']
    search_fields = ['id', 'title']
    # raw_id_fields = ['product']
    date_hierarchy = 'timestamp'
    # prepopulated_fields = {"slug": ["title"]}
    list_editable = ['active']
    list_display_links = ['title']

    # filter_horizontal = ['product']
    # filter_vertical = ['product']

    def products(self, obj):
        return obj.product_set.all().count()
