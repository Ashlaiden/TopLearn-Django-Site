from django.contrib import admin
from .models import *
from django.utils.safestring import mark_safe


# Register your models here.

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['id', 'title', 'shop_keeper', 'publish', 'status', 'product_status', 'offer', 'gallery', 'tags_count', 'custom_visit_count']
    readonly_fields = []
    ordering = ['-publish', 'title']
    list_filter = ['product_status', 'publish', 'offer', 'store']
    search_fields = ['id', 'title', 'description']
    raw_id_fields = ['store']
    date_hierarchy = 'publish'
    # prepopulated_fields = {"slug": ["title"]}
    list_editable = ['product_status']
    list_display_links = ['title']
    filter_horizontal = ['category', 'tags']

    def get_readonly_fields(self, request, obj=None):
        # Specify fields that should be read-only
        if obj:
            return super().get_readonly_fields(request, obj) + ['visit_count']
        return self.readonly_fields

    def shop_keeper(self, obj):
        obj_store = obj.store
        obj_store_status = str(obj.store_status)
        if obj_store:
            return obj_store.username
        elif obj_store_status.startswith('deleted'):
            return mark_safe('<span style="color: red;">deleted</span>')

    shop_keeper.short_description = 'Store'

    def custom_visit_count(self, obj):
        visit_count = obj.visit_count
        if visit_count == 0:
            return mark_safe('<span style="color: orange;">-</span>')
        else:
            return mark_safe(f'<span style="color: white;">{visit_count}</span>')

    custom_visit_count.short_description = 'visit_count'


    def gallery(self, obj):
        gallery_count = ProductGallery.object.filter(product_id=obj.id).count()
        return gallery_count

    def tags_count(self, obj):
        tags_count = Product.all_products.all_product_tags(obj=obj).distinct().count()
        return tags_count


@admin.register(ProductGallery)
class ProductGalleryAdmin(admin.ModelAdmin):
    list_display = ['id', 'title', 'product_id']
    ordering = ['-id']
    list_filter = ['id']
    search_fields = ['product_id', 'title']
    raw_id_fields = ['product']
    # date_hierarchy = 'publish'
    # prepopulated_fields = {"slug": ["title"]}
    # list_editable = ['product_status']
    list_display_links = ['title']
    # filter_horizontal = ['product']
