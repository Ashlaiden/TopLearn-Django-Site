from django.contrib import admin
from django.utils.safestring import mark_safe
from .models import *


# Register your models here.
@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['id', 'custom_owner', 'creation', 'payment_date', 'payment_method', 'is_paid', 'custom_owner_id', 'order_detail_count']
    ordering = ['-creation']
    list_filter = ['creation', 'is_paid', 'payment_date', 'owner_id']
    search_fields = ['id']
    raw_id_fields = ['owner']
    date_hierarchy = 'creation'
    # # prepopulated_fields = {"slug": ["title"]}
    list_editable = ['payment_method']
    list_display_links = ['custom_owner']
    # filter_horizontal = ['category', 'tags']

    def custom_owner(self, obj):
        obj_owner = obj.owner
        obj_owner_status = str(obj.owner_status)
        if obj_owner:
            return mark_safe(f'<span style="color: green;">{obj_owner.get_full_name()}</span>')
        elif obj_owner_status.startswith('deleted'):
            return mark_safe('<span style="color: red;">deleted</span>')

    custom_owner.short_description = 'Owner'

    def custom_owner_id(self, obj):
        obj_owner = obj.owner_id
        obj_owner_status = str(obj.owner_status)
        if obj_owner:
            return mark_safe(f'<span style="color: green;">{obj_owner}</span>')
        elif obj_owner_status.startswith('deleted'):
            return mark_safe('<span style="color: red;">deleted</span>')

    custom_owner_id.short_description = 'owner_id'

    def order_detail_count(self, obj):
        detail_count = OrderDetail.object.filter(order_id=obj.id).count()
        if detail_count == 0:
            return mark_safe(f'<span style="color: yellow;">{detail_count}</span>')
        else:
            return mark_safe(f'<span style="color: green;">{detail_count}</span>')

    order_detail_count.short_description = 'Detail-Count'

    # def tags_count(self, obj):
    #     tags_count = Product.all_products.all_product_tags(obj=obj).distinct().count()
    #     return tags_count


@admin.register(OrderDetail)
class OrderDetailAdmin(admin.ModelAdmin):
    list_display = ['id', 'custom_str', 'custom_product_id', 'creation', 'count', 'order_id']
    ordering = ['-order_id']
    # list_filter = ['creation']
    search_fields = ['order_id']
    raw_id_fields = ['order', 'product']
    date_hierarchy = 'creation'
    # # prepopulated_fields = {"slug": ["title"]}
    # list_editable = ['product_status']
    list_display_links = ['custom_str']
    # filter_horizontal = ['category', 'tags']

    def custom_str(self, obj):
        product_title = obj.product.title
        return mark_safe(f'<span style="color: green;">{product_title}</span>')

    custom_str.short_description = 'Product-title'

    def custom_product_id(self, obj):
        product_id = obj.product.id
        return mark_safe(f'<span style="color: pink;">{product_id}</span>')

    custom_product_id.short_description = 'Product-id'

    # def shop_keeper(self, obj):
    #     obj_store = obj.store
    #     obj_store_status = str(obj.store_status)
    #     if obj_store:
    #         return obj_store.username
    #     elif obj_store_status.startswith('deleted'):
    #         return mark_safe('<span style="color: red;">deleted</span>')
    #
    # shop_keeper.short_description = 'Store'
    #
    # def gallery(self, obj):
    #     gallery_count = ProductGallery.object.filter(product_id=obj.id).count()
    #     return gallery_count
    #
    # def tags_count(self, obj):
    #     tags_count = Product.all_products.all_product_tags(obj=obj).distinct().count()
    #     return tags_count

