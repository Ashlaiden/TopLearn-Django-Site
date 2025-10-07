from django.contrib.auth.models import User
from django.shortcuts import render, redirect
from .forms import ContactUsForm
from .models import ContactUs
from shop_settings.models import SiteSettings


# Create your views here.
def contact_us(request):
    if request.method == 'POST':
        contact_form = ContactUsForm(request.POST or None)
        # print(request.POST)
        if contact_form.is_valid():
            email_address = contact_form.cleaned_data.get('email_address')
            full_name = contact_form.cleaned_data.get('full_name')
            subject = contact_form.cleaned_data.get('subject')
            message = contact_form.cleaned_data.get('message')

            if request.user.is_authenticated:
                user_id = request.user.id
                sender_user = User.objects.get(id=user_id)

                contact_model = ContactUs.objects.create(
                    full_name=full_name, email_address=email_address, subject=subject, message=message, sender_user=sender_user
                )
                # print(sender_user, ': ', contact_model)
                contact_model.save()
                contact_form = ContactUsForm()
            elif request.user.is_anonymous:
                contact_model = ContactUs.objects.create(
                    full_name=full_name, email_address=email_address, subject=subject, message=message,
                    sender_user_status='anonymous'
                )
                # print('anonymous: ', contact_model)
                contact_model.save()
                contact_form = ContactUsForm()
            else:
                contact_model = ContactUs.objects.create(
                    full_name=full_name, email_address=email_address, subject=subject, message=message,
                    sender_user_status='None'
                )
                # print('else: ', contact_model)
                contact_model.save()
                contact_form = ContactUsForm()

        return redirect('shop-contact-urls:contact_us')
        # return render(request, 'shop_contact/contact-us.html', context)
    else:
        contact_form = ContactUsForm()
    context = {
        'contact_form': contact_form
    }
    return render(request, 'shop_contact/contact-us.html', context)


def about_us(request):
    setting = SiteSettings.setting_manager.get_active()
    context = {
        'setting': setting
    }
    return render(request, 'shop_contact/about-us.html', context)















