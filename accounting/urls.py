from django.urls import path
from .views import *

app_name = 'accounting-urls'

urlpatterns = [
    path('login/', login_page, name='login'),
    path('logout/', logout_page, name='logout'),
    path('register/', register_page, name='register')
]
