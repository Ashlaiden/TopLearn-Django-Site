from django.urls import path
from . import views


app_name = 'shop-contact-urls'

urlpatterns = [
    path('', views.contact_us, name='contact_us'),
    path('about-us/', views.about_us, name='about_us')
]


