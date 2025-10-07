"""
URL configuration for TopLearn project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
# Serving static files during development
from django.conf import settings
from django.conf.urls.static import static
from .views import *

# shop.views.render_partial
from shop.views import (
    header_partial,
    footer_partial,
    script_partial,
)


urlpatterns = [
    path('admin/', admin.site.urls),
    path('404', error404, name='error404'),

    # include shop.urls
    path('', include('shop.urls', namespace='shop-urls')),

    # include accounting.urls
    path('', include('accounting.urls', namespace='accounting-urls')),


    # include shop_product.urls
    path('product/', include('shop_product.urls', namespace='shop-product-urls')),


    # include shop_contact.urls
    path('contact/', include('shop_contact.urls', namespace='shop-contact-urls')),


    # include shop_contact.urls
    path('order/', include('shop_order.urls', namespace='shop-order-urls')),


    # include shop_settings.urls
    path('order/', include('shop_settings.urls', namespace='shop-settings-urls')),


    # shop.views.render_partials
    path('header_parital/', header_partial, name='header_partial'),
    path('footer_parital/', footer_partial, name='footer_partial'),
    path('script_parital/', script_partial, name='script_partial'),

]

# add static_root url to urlpatterns when DEBUG is True
if settings.DEBUG:
    urlpatterns = urlpatterns + static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
    urlpatterns = urlpatterns + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
