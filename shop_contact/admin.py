from django.contrib import admin
from .models import ContactUs
from django.utils.safestring import mark_safe


# Register your models here.
@admin.register(ContactUs)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['id', 'subject', 'full_name', 'timestamp', 'seen', 'status', 'anonymous']
    ordering = ['-timestamp']
    list_filter = ['status', 'timestamp', 'seen']
    search_fields = ['id', 'subject', 'message', 'full_name']
    raw_id_fields = ['sender_user']
    date_hierarchy = 'timestamp'
    # prepopulated_fields = {"slug": ["title"]}
    list_editable = ['status']
    list_display_links = ['subject']
    # filter_horizontal = ['category', 'tags']

    def anonymous(self, obj):
        is_anonymous = obj.sender_user
        sender_user_status = obj.sender_user_status
        if str(sender_user_status).startswith('deleted') and not is_anonymous:
            return mark_safe('<span style="color: red;">deleted-user</span>')
        elif not is_anonymous:
            return mark_safe('<img src="/static/admin/img/icon-yes.svg" alt="True">')
        else:
            return mark_safe(f'<span style="color: yellow;">{obj.sender_user_id}</span>')
            # return obj.sender_user_id

    # def tags_count(self, obj):
    #     tags_count = Product.all_products.all_product_tags(obj=obj).distinct().count()
    #     return tags_count

