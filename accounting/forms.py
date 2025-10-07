from django import forms

# function from accounting-logic
from .accountinglogic.mainlogic.existence import is_user_exist
from .accountinglogic.mainlogic.validation import passwd_is_not_valid


class LoginForm(forms.Form):
    user_name = forms.CharField(widget=forms.TextInput, required=True)
    passwd = forms.CharField(widget=forms.PasswordInput, required=True)
    login_remember = forms.BooleanField(widget=forms.CheckboxInput, required=False)

    # def clean_user_name(self):
    #     usr_name = self.cleaned_data.get('user_name')
    #     is_user_exist = User.objects.filter(username=usr_name).exists()
    #     if not is_user_exist:
    #         raise forms.ValidationError('کاربری با این مشخصات ثبت نام نکرده است!')
    #     else:
    #         return usr_name


class RegisterForm(forms.Form):
    first_name = forms.CharField(widget=forms.TextInput, max_length=50, required=True)
    last_name = forms.CharField(widget=forms.TextInput, max_length=50, required=True)
    user_name = forms.CharField(widget=forms.TextInput, max_length=70, required=True)
    # email_address = forms.CharField(widget=forms.EmailField, required=True)
    email_address = forms.EmailField(widget=forms.EmailInput, required=True)
    passwd_confirm = forms.CharField(widget=forms.PasswordInput, max_length=50, required=True)
    passwd = forms.CharField(widget=forms.PasswordInput, max_length=50, required=True)

    def clean_first_name(self):
        first_name = self.cleaned_data.get('first_name')
        if not str(first_name).isalpha():
            is_not_alpha = []
            for char in first_name:
                if not char.isalpha():
                    is_not_alpha.append(char)
            raise forms.ValidationError(f'شما نمی توانید از کاراکتر های {is_not_alpha} استفاده کنید.')
        else:
            return first_name

    def clean_last_name(self):
        last_name = self.cleaned_data.get('last_name')
        first_name = self.cleaned_data.get('first_name')
        if last_name == first_name:
            raise forms.ValidationError('نام و نام خانوادگی یکسان است!')
        elif not str(last_name).isalpha():
            is_not_alpha = []
            for char in str(last_name):
                if not str(char).isalpha() and not str(char).isspace():
                    is_not_alpha.append(char)
            if not is_not_alpha:
                return last_name
            else:
                raise forms.ValidationError(f'شما نمی توانید از کاراکتر های {str(is_not_alpha)} استفاده کنید.')

        else:
            return last_name

    def clean_user_name(self):
        usr_name = self.cleaned_data.get('user_name')
        if is_user_exist(usr_name):
            raise forms.ValidationError('این نام کاربری قبلا گرفته شده است!')
        else:
            return usr_name

    def clean_email_address(self):
        email_address = self.cleaned_data.get('email_address')
        if is_user_exist(email_address):
            raise forms.ValidationError('کاربری با این ایمیل از قبل وجود دارد.')
        else:
            return email_address


    def clean_passwd(self):
        passwd = self.cleaned_data.get('passwd')
        confirm_passwd = self.cleaned_data.get('passwd_confirm')
        result = passwd_is_not_valid(passwd, confirm_passwd)
        if result['value'] == 0:
            return passwd
        else:
            raise forms.ValidationError(result['error'])

