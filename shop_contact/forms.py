from django import forms
from django.core import validators

# function from contact-logic


class ContactUsForm(forms.Form):
    email_address = forms.EmailField(
        max_length=200, widget=forms.EmailInput(attrs={'placeholder': 'آدرس ایمیل'}), required=True,
        # validators= [
        #     validators.MaxLengthValidator(200, 'ادرس ایمیل نمی تواند بیشتر از 200 کاراکتر باشد.')
        # ]
    )
    full_name = forms.CharField(
        max_length=150, widget=forms.TextInput(attrs={'placeholder': 'نام و نام خانوادگی'}), required=True,
        # validators=[
        #     validators.MaxLengthValidator(150, 'نام شما نمی تواند بیشتر از 150 کاراکتر باشد.')
        # ]
    )
    subject = forms.CharField(
        max_length=300, widget=forms.TextInput(attrs={'placeholder': 'موضوع پیام'}), required=False,
        # validators=[
        #     validators.MaxLengthValidator(300, 'موضوع پیام نمی تواند بیشتر از 300 کاراکتر باشد.')
        # ]
    )
    message = forms.CharField(
        max_length=2000, widget=forms.Textarea(attrs={'placeholder': 'متن پیام...'}), required=False,
        # validators=[
        #     validators.MaxLengthValidator(2000, 'متن پیام نمی تواند بیشتر از 2000 کاراکتر باشد.')
        # ]
    )


