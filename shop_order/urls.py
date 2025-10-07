from django.urls import path
from . import views


app_name = 'shop-order-url'

urlpatterns = [
    path('cart/', views.orders_cart, name='order_cart'),
    path('addtoorderdetail/', views.add_to_order_detail, name='add_to_order_detail'),
    path('removefromorderdetail/', views.remove_from_order_detail, name='remove_from_order_detail'),
    path('removeorderdetail/', views.remove_order_detail, name='remove_order_detail'),
    path('addneworder/', views.add_to_order, name='add_new_order'),
    path('removefromorder/', views.remove_from_order, name='remove_from_order')
]



