from django.contrib.auth.models import User
from django.db.models.signals import pre_delete
from django.dispatch import receiver
from shop_product.models import Product
from shop_contact.models import ContactUs
from django.utils import timezone


# Create a special 'deleted' author instance
# special_author, created = User.objects.get_or_create(id=1)


# Use a signal to handle the deletion of authors
@receiver(pre_delete, sender=User)
def pre_delete_user_handler(sender, instance, **kwargs):
    print('deletion in progress...')
    # Set all books with the deleted author to the special 'deleted' author
    products = Product.object.filter(store=instance).all()
    contacts = ContactUs.objects.filter(sender_user=instance).all()

    print(instance)
    print(products)
    print(contacts)

    # Deleted attribute
    deleted = f'deleted-{instance.username}-{instance.pk}-({instance.first_name}-{instance.last_name})--{timezone.now()}'

    print(deleted)

    if products:
        for product in products:
            product.store_status = deleted
            print(f'before_save: {product}')
            product.save()
            print(f'after_save: {product}')

    if contacts:
        for contact in contacts:
            contact.sender_user_status = deleted
            print(f'before_save: {contact}')
            contact.save()
            print(f'after_save: {contact}')

