from django.db import models
from django.db.models.signals import pre_delete
from django.dispatch import receiver
from django.urls import reverse
from django.utils import timezone
from django.contrib.auth.models import User
from django.db.models import Q
from shop_category.models import ProductCategory
from shop_tag.models import Tag
from shop_contact.models import ContactUs

# Import the slugify function
# from django.template.defaultfilters import slugify

# import custom modules
from core.core.file_presave import upload_image_path
from core.core.slug_auto_generate import slug_generator
# from .core.slug_auto_generate import slug_generator


# Managers


# Product Managers-------------------------------------------
class AdminPublishedManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(product_status=Product.ProductStatus.PUBLISHED)

    def search(self, query):
        lookup = (
                Q(title__icontains=query) |
                Q(description__icontains=query) |
                Q(tag__title__icontains=query)
        )
        return self.get_queryset().filter(lookup).distinct()

    def get_by_category(self, category_name):
        return self.get_queryset().filter(category__slug__iexact=category_name)

    def related_products_by_categories(self, obj):
        return self.get_queryset().filter(category__product=obj).distinct()

    def product_tags(self, obj):
        return self.get_queryset().get(id=obj.id).tags.all().distinct()

    def related_products_by_tags(self, obj):
        return self.get_queryset().filter(product_status=obj.status).distinct()

    def get_price(self, product_id):
        product = self.get_queryset().filter(id=product_id).first()
        return product.price

    def get_products_by_group_category(self, group_slug):
        return self.get_queryset().filter(category__group_category__slug__iexact=group_slug)

    def most_visited(self, count: int = None):
        if count > 0:
            return self.get_queryset().order_by('-visit_count').all()[:count]
        else:
            return self.get_queryset().order_by('-visit_count').all()

    def latest_product(self, count: int = None):
        if count > 0:
            return self.get_queryset().order_by('-created').all()[:count]
        else:
            return self.get_queryset().order_by('-created').all()



class AllProductsManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().all()

    def all_product_tags(self, obj):
        return self.get_queryset().get(id=obj.id).tags.all().distinct()


class AvailableManager(models.Manager):
    def get_queryset(self):
        all_published = super().get_queryset().filter(product_status=Product.ProductStatus.PUBLISHED)
        queryset = []
        for obj in all_published:
            if obj.inventory != 0:
                queryset.append(obj)
        return super().get_queryset().filter(pk__in=[obj.pk for obj in queryset])

# class AvailableManager(models.Manager):
#     def get_queryset(self):
#         queryset = Product.object.none()
#         all_published = super().get_queryset().filter(Product.ProductStatus.PUBLISHED)
#         for obj in all_published:
#             if obj.inventory != 0:
#                 queryset |= obj
#         return super().get_queryset(queryset)


# Create your models here.

# Product---------------------------------------------------
class Product(models.Model):
    store = models.ForeignKey(User, null=True, on_delete=models.SET_NULL, related_name="store_products")
    store_status = models.CharField(max_length=300, null=True, default='existed', blank=True)
    title = models.CharField(max_length=150, null=False)
    description = models.TextField()
    price = models.IntegerField()
    image = models.ImageField(upload_to=upload_image_path, null=True, blank=True)
    slug = models.SlugField(max_length=250, blank=True, allow_unicode=True)
    inventory = models.IntegerField(default=0)
    sold = models.IntegerField(default=0)
    offer = models.BooleanField(default=False)
    offer_price = models.IntegerField(blank=True, null=True)
    category = models.ManyToManyField(ProductCategory)
    tags = models.ManyToManyField(Tag, blank=True)
    visit_count = models.IntegerField(default=0)

    class Status(models.TextChoices):
        DRAFT = "DF", 'draft'
        PUBLISHED = "PB", 'published'

    class ProductStatus(models.TextChoices):
        DRAFT = "DF", 'draft'
        PUBLISHED = "PB", 'published'
        REJECTED = "RJ", 'rejected'

    # choice field
    status = models.CharField(max_length=2, choices=Status.choices, default=Status.PUBLISHED)
    product_status = models.CharField(max_length=2, choices=ProductStatus.choices, default=ProductStatus.DRAFT)
    # Date
    publish = models.DateTimeField(default=timezone.now)
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)

    object = models.Manager()
    admin_published = AdminPublishedManager()
    # user_published = UserPublishedManager()
    available = AvailableManager()
    all_products = AllProductsManager()

    class Meta:
        ordering = ['-publish']
        indexes = [
            models.Index(fields=['-publish'])
        ]

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('shop-product-urls:product_pk', args=[{self.id}])

    # Override the save method
    # def save(self, *args, **kwargs):
    #     # Generate a slug from the title
    #     self.slug = slugify(self.title)
    #     # Call the save method of the parent class
    #     super(Product, self).save(*args, **kwargs)

    # make slug from title with slug_generator in .core.slug_auto_generate
    def save(self, *args, **kwargs):
        # Generate a slug from the title
        if not self.slug:
            self.slug = slug_generator(self.title, alternative='-')
        # Call the save method of the parent class
        # Generate ID
        if not self.id:
            # Find the maximum existing custom_id and start from there
            max_id = Product.object.aggregate(models.Max('id'))['id__max']
            if max_id is not None:
                self.id = max_id + 1
            else:
                self.id = 471  # Start from 471 if no records exist yet
        super(Product, self).save(*args, **kwargs)


class ProductGallery(models.Model):
    title = models.CharField(max_length=150)
    image = models.ImageField(upload_to=upload_image_path, null=False, blank=True)
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='Gallery', related_query_name='gallery')

    object = models.Manager()

    class Meta:
        ordering = ['-id']
        indexes = [
            models.Index(fields=['-id'])
        ]

    def __str__(self):
        return self.title

# make slug from title with slug_generator in .core.slug_auto_generate
    def save(self, *args, **kwargs):
        # Generate ID
        if not self.id:
            # Find the maximum existing custom_id and start from there
            max_id = ProductGallery.object.aggregate(models.Max('id'))['id__max']
            if max_id is not None:
                self.id = max_id + 1
            else:
                self.id = 471  # Start from 471 if no records exist yet
        super(ProductGallery, self).save(*args, **kwargs)

