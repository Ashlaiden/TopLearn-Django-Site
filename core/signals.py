from django.contrib.auth.models import User
from django.db.models.signals import pre_delete, pre_save
from django.dispatch import receiver
from django.utils import timezone
from shop_product.models import Product
from shop_contact.models import ContactUs
from shop_order.models import Order
from shop_settings.models import SiteSettings


# Create a special 'deleted' author instance
# special_author, created = User.objects.get_or_create(id=1)


# Use a signal to handle the deletion of authors
@receiver(pre_delete, sender=User)
def pre_delete_user_handler(sender, instance, **kwargs):
    # print('deletion in progress...')
    # Set all books with the deleted author to the special 'deleted' author
    products = Product.object.filter(store=instance).all()
    contacts = ContactUs.objects.filter(sender_user=instance).all()
    orders = Order.object.filter(owner=instance).all()

    # print(instance)
    # print(products)
    # print(contacts)

    # Deleted attribute
    deleted = f'deleted-[{instance.username}]-[{instance.pk}]-({instance.first_name}-{instance.last_name})--[{timezone.now()}]'

    # print(deleted)

    if products:
        for product in products:
            product.store_status = deleted
            # print(f'before_save: {product.store_status}')
            product.save()
            # print(f'after_save: {product.store_status}')

    if contacts:
        for contact in contacts:
            contact.sender_user_status = deleted
            # print(f'before_save: {contact.sender_user_status}')
            contact.save()
            # print(f'after_save: {contact.sender_user_status}')

    if orders:
        for order in orders:
            order.owner_status = deleted
            # print(f'before_save: {order.owner_status}')
            order.save()
            # print(f'after_save: {order.owner_status}')


# Use a signal to handle the deletion of authors
@receiver(pre_save, sender=SiteSettings)
def pre_save_settings_handler(sender, instance, **kwargs):
    if instance.active:
        settings = SiteSettings.object.filter(active=True).all()

        if settings:
            for setting in settings:
                setting.active = False
                setting.save()

