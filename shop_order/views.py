import locale

from django.contrib import messages
from django.http import JsonResponse, HttpResponseRedirect, HttpResponse
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.urls import reverse

import accounting.urls
from .forms import AddToOrder, RemoveFromOrder, AddToOrderDetail, RemoveFromOrderDetail, RemoveOrderDetail
from .models import Order, OrderDetail
from shop_product.models import Product


# Create your views here.
@login_required
def add_to_order(request):
    new_order_form = AddToOrder(request.POST or None)
    user = request.user

    if new_order_form.is_valid():
        order = Order.order_manager.get_active_order(user).first()
        if order is None:
            order = Order.object.create(owner=user, is_paid=False)

        product_id = new_order_form.cleaned_data.get('product_id')
        count = new_order_form.cleaned_data.get('count')
        if count < 0:
            count = 1
        price = Product.admin_published.get_price(product_id)

        try:
            order_detail = OrderDetail.order_detail_manager.get_id(order=order, product_id=product_id)
            if order_detail:
                detail_count = order_detail.count
                order_detail.count = detail_count + count
                order_detail.save()
        except:
            order.orderdetail_set.create(product_id=product_id, count=count, price=price)

    # return JsonResponse({'message': 'Product added successfully'})
    # Get the previous URL from the HTTP Referer header
    # previous_url = request.META.get('HTTP_REFERER')
    #
    # # Redirect to the previous URL
    # return HttpResponseRedirect(previous_url)
    # Set the previous URL in the session
    # request.session['previous_url'] = request.build_absolute_uri()
    #
    # # Redirect to the previous URL
    # return HttpResponseRedirect(request.session.get('previous_url', '/'))
    # Get the previous URL from the HTTP Referer header
    # previous_url = request.META.get('HTTP_REFERER')
    #
    # if previous_url:
    #     # Redirect to the previous URL without any query parameters
    #     return redirect(previous_url)
    #
    # # Handle the case when HTTP_REFERER is not available
    # # You can provide a default URL or a fallback URL here
    # return redirect('/default-url/')
    # JavaScript to go back to the previous page
    return render(request, 'component/go_back.html')


@login_required
def remove_from_order(request):
    remove_order_form = RemoveFromOrder(request.POST or None)
    user = request.user

    if remove_order_form.is_valid():
        order = Order.order_manager.get_active_order(user).first()
        if order is None:
            return JsonResponse({'message': 'You do not have any active Order!'})

        product_id = remove_order_form.cleaned_data.get('product_id')
        count = remove_order_form.cleaned_data.get('count')
        try:
            order_detail = OrderDetail.order_detail_manager.get_queryset().get(
                order=order, product_id=product_id
            )
            if order_detail:
                detail_count = order_detail.count
                if count == detail_count:
                    order_detail.delete()
                else:
                    c = detail_count - count
                    if c == 0:
                        order_detail.delete()
                    else:
                        order_detail.count = detail_count - count
                        order_detail.save()
            return redirect(f'{Product.admin_published.get(id=product_id).get_absolute_url()}')
        except:
            # return JsonResponse({'message': 'There is a problem to Remove Product!'})
            # Get the previous URL from the HTTP Referer header
            # previous_url = request.META.get('HTTP_REFERER')
            #
            # # Redirect to the previous URL
            # return HttpResponseRedirect(previous_url)
            # Set the previous URL in the session
            # request.session['previous_url'] = request.build_absolute_uri()
            #
            # # Redirect to the previous URL
            # return HttpResponseRedirect(request.session.get('previous_url', '/'))
            # Get the previous URL from the HTTP Referer header
            # previous_url = request.META.get('HTTP_REFERER')
            #
            # if previous_url:
            #     # Redirect to the previous URL without any query parameters
            #     return redirect(previous_url)
            #
            # # Handle the case when HTTP_REFERER is not available
            # # You can provide a default URL or a fallback URL here
            # return redirect('/default-url/')
            # JavaScript to go back to the previous page
            # messages.success(request, "Product added successfully!")
            # return redirect(f'{Product.admin_published.get(id=product_id).get_absolute_url()}')
            return JsonResponse({'message': 'somthing bad happened!'})
    # return JsonResponse({'message': 'Product Removed successfully'})
    # Get the previous URL from the HTTP Referer header
    # previous_url = request.META.get('HTTP_REFERER')
    #
    # # Redirect to the previous URL
    # return HttpResponseRedirect(previous_url)
    # Set the previous URL in the session
    # request.session['previous_url'] = request.build_absolute_uri()
    #
    # # Redirect to the previous URL
    # return HttpResponseRedirect(request.session.get('previous_url', '/'))
    # Get the previous URL from the HTTP Referer header
    # previous_url = request.META.get('HTTP_REFERER')
    #
    # if previous_url:
    #     # Redirect to the previous URL without any query parameters
    #     return redirect(previous_url)
    #
    # # Handle the case when HTTP_REFERER is not available
    # # You can provide a default URL or a fallback URL here
    # return redirect('/default-url/')
    # JavaScript to go back to the previous page
    # messages.success(request, 'Product added successfully!')
    # return redirect(f'{Product.admin_published.get(id=product_id).get_absolute_url()}')
    return JsonResponse({'message': 'somthing bad happened!'})


def orders_cart(request):
    if request.user.is_authenticated:
        cart = Order.order_manager.get_active_order(request.user).first()
        carts = Order.object.get(id=1)
        orders = None
        if cart is not None:
            orders = cart.orderdetail_set.all()
        else:
            orders = []

        total_orders_price = 0
        tax_amount = 0
        if orders is not None:
            total_orders_price = sum(order.price for order in orders)
            # Calculate 9% tax
            tax_percentage = 9
            tax_amount = (total_orders_price * tax_percentage) / 100

        total_price = total_orders_price + tax_amount

        # Set the locale to 'en_US' for comma as thousands separator
        locale.setlocale(locale.LC_ALL, 'fa_IR.UTF-8')
        total_orders_price = locale.format_string('%d', total_orders_price, grouping=True)
        tax_amount = locale.format_string('%d', tax_amount, grouping=True)
        total_price = locale.format_string('%d', total_price, grouping=True)

        context = {
            'orders': orders,
            'total_orders_price': total_orders_price,
            'tax': tax_amount,
            'total_price': total_price
        }
        return render(request, 'shop_order/cart.html', context)
    else:
        return redirect('accounting-urls:login')


def add_to_order_detail(request):
    order_form = AddToOrderDetail(request.POST or None)

    if order_form.is_valid():
        detail_id = order_form.cleaned_data.get('order_id')
        order_detail = OrderDetail.order_detail_manager.get_by_id(detail_id)
        order_detail.count += 1
        order_detail.save()
    return JsonResponse({'message': 'order added'})


def remove_from_order_detail(request):
    order_form = RemoveFromOrderDetail(request.POST or None)

    if order_form.is_valid():
        # print(order_form)
        detail_id = order_form.cleaned_data.get('order_id')
        # print(request)
        # print(detail_id)
        order_detail = OrderDetail.order_detail_manager.get_by_id(detail_id)
        # print(order_detail)
        count = order_detail.count
        # print(count)
        if count == 1:
            order_detail.delete()
            # print('deleted')
        else:
            order_detail.count -= 1
            # print(count)
            order_detail.save()
            # print(order_detail.count)
    return JsonResponse({'message': 'order removed'})


def remove_order_detail(request):
    order_form = RemoveOrderDetail(request.POST or None)

    if order_form.is_valid():
        detail_id = order_form.cleaned_data.get('order_id')
        order_detail = OrderDetail.order_detail_manager.get_by_id(detail_id)
        order_detail.delete()
    return JsonResponse({'message': 'order deleted'})


















