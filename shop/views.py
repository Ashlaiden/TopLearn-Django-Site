from django.shortcuts import render
from django.views.generic import TemplateView
from shop_product.models import Product
from shop_slider.models import ProductSlider
from shop_settings.models import SiteSettings, FooterTableHead, FooterTableRow
from shop_category.models import GroupCategory, ProductCategory
from core.core.make_data_grouper import make_data_grouper


# Create your views here.

# Home Page
def index(request):
    product_slider = ProductSlider.slider_manager.all()
    group_categories = GroupCategory.group_categories_manager.all()
    categories = []
    for group in group_categories:
        products = Product.admin_published.get_products_by_group_category(group.slug)[:8]
        products_grouped = make_data_grouper(4, products)
        # product_categories = ProductCategory.product_categories_manager.get_categories_by_group(group_name=group.slug)
        # products = {}
        # for category in product_categories:
        data = {'group': group, 'products': products_grouped}
        categories.append(data)

    most_visited = Product.admin_published.most_visited(8)
    latest_product = Product.admin_published.latest_product(8)

    most_visited_grouped = make_data_grouper(4, most_visited)
    latest_product_grouped = make_data_grouper(4, latest_product)

    context = {
        'sliders': product_slider,
        'categories': categories,
        'most_visited': most_visited_grouped,
        'latest_product': latest_product_grouped
    }
    return render(request, 'shop/index.html', context)


# Partials Views

# def partial_view(request, *args, **kwargs):
#     result = kwargs['arg1'] + kwargs['arg2']
#     kwargs['result'] = result
#     return render(request, 'partial_view.html', kwargs)


# class PartialView(TemplateView):
#     template_name = 'partial_view.html'
#
#     def get_context_data(self, **kwargs):
#         result = kwargs['arg1'] + kwargs['arg2']
#         kwargs['result'] = result
#         return super(PartialView, self).get_context_data(**kwargs)

def header_partial(request):
    logo = SiteSettings.setting_manager.get_active().site_logo
    context = {
        'logo': logo
    }
    return render(request, 'parent/header.html', context)


def footer_partial(request):
    tables = FooterTableHead.table_manager.get_tables()
    site_setting = SiteSettings.setting_manager.get_active()
    about_us = site_setting.about_us

    context = {
        'tables': tables,
        'about_us': about_us
    }
    return render(request, 'parent/footer.html', context)


def script_partial(request):
    context = {

    }
    return render(request, 'parent/script.html', context)


# def pagination_partial(request, model_name, **kwargs):
#     qs = model_name.object.none()
#     qs = qs.append(kwargs)
#     context = {
#         'page_obj': qs
#     }
#     return render(request, 'partial/paginating.html', context)


# class PaginationPartial(TemplateView):
#     template_name = 'partial/paginating.html'
#
#     def get_context_data(self, model_name, *args, **kwargs):
#
#         return super(PaginationPartial, self).get_context_data(qs)












