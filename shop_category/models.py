from django.db import models
from django.urls import reverse

from core.core.slug_auto_generate import slug_generator
# from shop_product.models import Product


# ModelManager
class GroupCategoriesManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(active=True)

    def get_categories_by_group(self, category_name):
        return self.get_queryset().filter(group_category=category_name)


class ProductCategoriesManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(active=True)

    def get_categories_by_group(self, group_name):
        return self.get_queryset().filter(group_category__slug__iexact=group_name)


# Create your models here.
class GroupCategory(models.Model):
    title = models.CharField(max_length=150)
    name = models.CharField(max_length=150)
    slug = models.SlugField(blank=True, unique=True)
    active = models.BooleanField(default=True)
    # timestamp = models.DateTimeField(auto_now_add=True)
    # product = models.ManyToManyField(Product)

    object = models.Manager()
    group_categories_manager = GroupCategoriesManager()

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['-title']
        indexes = [
            models.Index(fields=['-title'])
        ]

    def save(self, *args, **kwargs):
        # Generate a slug from the title
        if not self.slug:
            self.slug = slug_generator(self.title, alternative='-')
        # Call the save method of the parent class
        super(GroupCategory, self).save(*args, **kwargs)


class ProductCategory(models.Model):
    title = models.CharField(max_length=150)
    name = models.CharField(max_length=150)
    slug = models.SlugField(blank=True, unique=True)
    active = models.BooleanField(default=True)
    group_category = models.ForeignKey(GroupCategory, on_delete=models.PROTECT)
    # timestamp = models.DateTimeField(auto_now_add=True)
    # product = models.ManyToManyField(Product)

    object = models.Manager()
    product_categories_manager = ProductCategoriesManager()

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['-title']
        indexes = [
            models.Index(fields=['-title'])
        ]

    def get_absolute_url(self):
        return reverse('shop-product-urls:product_list_by_category', args={self.slug})

    def save(self, *args, **kwargs):
        # Generate a slug from the title
        if not self.slug:
            self.slug = slug_generator(self.title, alternative='-')
        # Call the save method of the parent class
        super(ProductCategory, self).save(*args, **kwargs)



