from django.urls import path
from . import views

app_name = 'shop-urls'

urlpatterns = [
    path('', views.index, name='home'),

]
