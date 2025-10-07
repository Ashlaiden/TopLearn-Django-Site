from django.db import models
from core.core.file_presave import upload_image_path
from django.db.models.signals import pre_save
from django.dispatch import receiver


# create ModelManager
class ProductSliderManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(active=True)


# Create your models here.
class ProductSlider(models.Model):
    id = models.PositiveIntegerField(primary_key=True, unique=True, editable=False)
    title = models.CharField(max_length=120)
    description = models.TextField(max_length=500)
    link = models.URLField()
    image = models.ImageField(upload_to=upload_image_path, null=True, blank=True)
    active = models.BooleanField(default=True)
    timestamp = models.DateTimeField(auto_now_add=True)

    object = models.Manager()
    slider_manager = ProductSliderManager()

    class Meta:
        ordering = ['-timestamp']
        indexes = [
            models.Index(fields=['-timestamp'])
        ]

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.id:
            # Find the maximum existing custom_id and start from there
            max_id = ProductSlider.object.aggregate(models.Max('id'))['id__max']
            if max_id is not None:
                self.id = max_id + 1
            else:
                self.id = 471  # Start from 471 if no records exist yet
        super(ProductSlider, self).save(*args, **kwargs)


# Signal handler to set the unique_id before saving the instance
# @receiver(pre_save, sender=ProductSlider)
# def pre_save_custom_id(sender, instance, **kwargs):
#     instance.id = customize_id(instance.id)
#
#
# # Register the signal
# pre_save.connect(pre_save_custom_id, sender=ProductSlider)

