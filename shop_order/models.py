from django.db import models
from django.contrib.auth.models import User
from shop_product.models import Product


# ModelManagers
class OrderManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().all()

    def get_active_order(self, user):
        return self.get_queryset().filter(owner_id=user.id, is_paid=False)


class OrderDetailManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().all()

    def get_id(self, order, product_id):
        return self.get_queryset().get(order_id=order.id, product_id=product_id)

    def get_by_id(self, pk):
        try:
            return self.get_queryset().get(id=pk)
        except:
            return None

# Create your models here.
class Order(models.Model):
    owner = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    owner_status = models.CharField(max_length=300, default='existed', null=True, blank=True)
    is_paid = models.BooleanField(default=False)
    creation = models.DateTimeField(auto_now_add=True)
    payment_date = models.DateTimeField(blank=True, null=True)

    class PaymentMethod(models.TextChoices):
        UNPAID = "NP", 'unpaid'

    payment_method = models.CharField(max_length=2, choices=PaymentMethod.choices, default=PaymentMethod.UNPAID)

    object = models.Manager()
    order_manager = OrderManager()

    class Meta:
        ordering = ['-creation']
        indexes = [
            models.Index(fields=['-creation'])
        ]

    def __str__(self):
        return self.owner.get_full_name()


class OrderDetail(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    price = models.IntegerField()
    count = models.IntegerField(default=0)
    creation = models.DateTimeField(auto_now_add=True)

    object = models.Manager()
    order_detail_manager = OrderDetailManager()

    class Meta:
        ordering = ['-creation']
        indexes = [
            models.Index(fields=['-creation'])
        ]

    def __str__(self):
        return self.product.title

