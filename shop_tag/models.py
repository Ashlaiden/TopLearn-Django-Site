from django.db import models
from django.urls import reverse
# from shop_product.models import Product

# import custom options
from core.core.slug_auto_generate import slug_generator


# ModelManager
class ActiveTags(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(active=True)


# Create your models here.
class Tag(models.Model):
    title = models.CharField(max_length=120)
    slug = models.SlugField(blank=True)
    timestamp = models.DateTimeField(auto_now_add=True)
    active = models.BooleanField(default=True)

    object = models.Manager()
    active_tag = ActiveTags()

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['-timestamp']
        indexes = [
            models.Index(fields=['-timestamp'])
        ]

    def get_absolute_url(self):
        return reverse('shop-product-urls:product_list_by_tag', args={self.slug})

    def save(self, *args, **kwargs):
        # Generate a slug from the title
        if not self.slug:
            self.slug = slug_generator(self.title, alternative='_')
        # Call the save method of the parent class
        super(Tag, self).save(*args, **kwargs)
