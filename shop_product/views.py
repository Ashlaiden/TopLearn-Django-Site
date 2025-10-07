import shop_product.urls
from django.shortcuts import render, redirect
from django.views.generic import ListView

from shop_order.forms import AddToOrder
from .models import Product, ProductGallery
from shop_category.models import ProductCategory, GroupCategory
from django.http import Http404
from core.core.make_data_grouper import make_data_grouper
from shop_tag.models import Tag
from shop_order.models import Order, OrderDetail


# Create your views here.

def product_list(request):

    context = {

    }
    return render(request, 'shop_products/product_list.html', context)


class ProductList(ListView):
    template_name = 'shop_products/product_list.html'
    paginate_by = 6

    def get_queryset(self):
        return Product.admin_published.all()


class ProductListByCategory(ListView):
    template_name = 'shop_products/product_list.html'
    paginate_by = 6

    def get_queryset(self):
        # print(self.kwargs)
        category_name = self.kwargs['category_name']
        # print(category_name)
        category = ProductCategory.product_categories_manager.filter(slug__iexact=category_name).first()
        # print(category)category
        if category is None:
            raise Http404('category not found!')
        else:
            return Product.admin_published.get_by_category(category_name)


class ProductListByTag(ListView):
    template_name = 'shop_products/product_list.html'
    paginate_by = 6

    # def get(self, request, *args, **kwargs):
    #     tag_name = request.GET.get('tag_name')
    #     # category_name = request.GET.get('category')
    #
    #     print(f"Tag: {tag_name}")
    #
    #     return super().get(request, *args, **kwargs)

    def get_queryset(self):
        tag_slug = self.kwargs['tag_name']
        # print(tag_slug)
        # print(self.request)
        # tag_name = self.kwargs['tag_name']
        # print(category_name)
        tag = Tag.active_tag.get(slug__iexact=tag_slug)
        # print(tag)
        # print(f'{tag}: {tag.id}, {tag.slug}, {tag.title}, {tag.timestamp}')
        product_by_tags = tag.product_set.all()
        # print(product_by_tags)
        # print(category)category
        if tag_slug is None:
            raise Http404('tag not found!')
        elif tag is None:
            raise Http404('tag-module not found!')
        else:
            # return Tag.active_tag.products_by_tag(tag)
            return product_by_tags


def product_pk(request, pk):
    obj_id = str(pk).replace('{', '').replace('}', '')
    obj = Product.admin_published.get(id=obj_id)
    obj_slug = str(obj.slug)
    return redirect('shop-product-urls:product_detail', obj_id, obj_slug)


def product_detail(request, pk, slug):
    try:
        obj = Product.admin_published.get(id=pk)
        order_form = AddToOrder(request.POST or None, initial={'product_id': obj.id})
        user = request.user

        if obj:
            obj.visit_count += 1
            obj.save()
            gallery = ProductGallery.object.filter(product_id=pk)
            gallery_grouped = list(make_data_grouper(3, iterable=gallery))
            related_products = Product.admin_published.related_products_by_categories(obj)
            related_products_grouped = list(make_data_grouper(3, iterable=related_products))
            # tags = Tag.active_tag.product_tags(obj)
            tags = Product.admin_published.product_tags(obj=obj)
            order_detail = None
            if request.user.is_authenticated:
                order_detail = obj.orderdetail_set.filter(order__owner=request.user, order__is_paid=False).first()
            have_order_detail = True
            if order_detail is None:
                have_order_detail = False
            context = {
                'obj': obj,
                'galleries': gallery_grouped,
                'related_products': related_products_grouped,
                'tags': tags,
                'add_to_order': order_form,
                'order_detail': order_detail,
                'have_order_detail': have_order_detail
            }
            return render(request, 'shop_products/product_detail.html', context)
        else:
            raise Http404('Product not found!')
    except ModuleNotFoundError:
        raise Http404('Product not found!')


class SearchFieldProduct(ListView):
    template_name = 'shop_products/product_list.html'
    paginate_by = 6

    def get_queryset(self):
        try:
            request = self.request
            query = request.GET.get('search')
            if query is not None:
                try:
                    items = Product.admin_published.search(query)
                    if items:
                        return items
                    else:
                        return Product.admin_published.none()

                except:
                    return Product.admin_published.none()
            else:
                return Product.admin_published.none()
                # return redirect('error404')
        except:
            return Product.admin_published.none()


# Partial Views
def product_list_side_bar_partial(request):
    group_category = GroupCategory.group_categories_manager.all()
    product_category = ProductCategory.product_categories_manager.all()
    context = {
        'group_categories': group_category,
        'product_categories': product_category
    }
    return render(request, 'partial/product_list_side_bar.html', context)

