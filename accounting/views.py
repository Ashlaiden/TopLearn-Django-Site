from django.shortcuts import render, redirect
from django.contrib.auth import (
    login,
    logout,
    get_user_model,
    authenticate,
)
from django.contrib.auth.models import User
from .forms import *


def login_page(request):
    if request.user.is_authenticated:
        return redirect('/')
    login_form = LoginForm(request.POST or None)
    if login_form.is_valid():
        usr_name = login_form.cleaned_data.get('user_name')
        password = login_form.cleaned_data.get('passwd')
        usr = authenticate(request, username=usr_name, password=password)
        if usr is not None:
            login(request, usr)
            return redirect('/')
        else:
            login_form.add_error('user_name', 'کاربری با این مشخصات یافت نشد!')
    context = {
        'form': login_form
    }
    if request.method != 'POST':
        context['form'] = LoginForm()
    return render(request, 'accounting/login.html', context)


def logout_page(request):
    if request.user.is_authenticated:
        logout(request)
        return redirect('/')
    else:
        return redirect('/login')


def register_page(request):
    if request.user.is_authenticated:
        return redirect('/')
    register_form = RegisterForm(request.POST or None)
    if register_form.is_valid():
        cd = register_form.cleaned_data
        user_name = cd.get('user_name')
        email_address = cd.get('email_address')
        passwd = cd.get('passwd')
        first_name = cd.get('first_name')
        last_name = cd.get('last_name')
        User.objects.create_user(
            username=user_name,
            email=email_address,
            password=passwd,
            first_name=first_name,
            last_name=last_name
        )
        return redirect('/login')
    context = {
        'form': register_form
    }
    return render(request, 'accounting/register.html', context)















