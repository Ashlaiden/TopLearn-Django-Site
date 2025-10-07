from django.urls import path, re_path
from shop_product import views

app_name = 'shop-product-urls'

urlpatterns = [
    path('list/', views.ProductList.as_view(), name='product_list'),
    path('list/<category_name>', views.ProductListByCategory.as_view(), name='product_list_by_category'),
    path('taglist/<tag_name>', views.ProductListByTag.as_view(), name='product_list_by_tag'),
    # re_path(r'^list/(?P<tag_name>[\w-]+)/$', views.ProductListByTag.as_view(), name='product_list_by_tag'),
    path('list-fbv/', views.product_list, name='product_list-function'),
    path('<pk>/', views.product_pk, name='product_pk'),
    path('<pk>/<slug>', views.product_detail, name='product_detail'),
    path('search', views.SearchFieldProduct.as_view(), name='search_field_product'),

    # render_partial
    path('product_list_side_bar_partial/', views.product_list_side_bar_partial, name='product_list_side_bar_partial')
]
