from django.db import models
from django.contrib.auth.models import User


# Create your models here.
class ContactUs(models.Model):
    full_name = models.CharField(max_length=150)
    email_address = models.EmailField(max_length=150, null=False)
    subject = models.CharField(max_length=300)
    message = models.TextField()
    timestamp = models.DateTimeField(auto_now_add=True)
    seen = models.BooleanField(default=False)
    sender_user = models.ForeignKey(User, null=True, blank=True, on_delete=models.SET_NULL)
    sender_user_status = models.CharField(max_length=300, null=True, default='existed', blank=True)

    class Status(models.TextChoices):
        WAITING = "WT", 'waiting'
        ANSWERED = "AN", 'answered'
        TROUBLED = "IP", 'troubled'
        REJECTED = "RJ", 'rejected'

    status = models.CharField(max_length=2, choices=Status.choices, default=Status.WAITING)

    class Meta:
        ordering = ['-timestamp']
        indexes = [
            models.Index(fields=['-timestamp'])
        ]

    def __str__(self):
        return self.subject

