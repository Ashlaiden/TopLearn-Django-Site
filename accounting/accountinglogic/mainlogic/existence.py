from django.contrib.auth.models import User


# existence function
def is_user_exist(item, email_address=False):
    if email_address:
        user_exist = User.objects.filter(email=item).exists()
        if user_exist:
            return True
        else:
            return False
    else:
        user_exist = User.objects.filter(username=item).exists()
        if user_exist:
            return True
        else:
            return False
