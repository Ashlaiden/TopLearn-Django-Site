from django import forms


class AddToOrder(forms.Form):
    product_id = forms.IntegerField(widget=forms.HiddenInput)
    count = forms.IntegerField(widget=forms.NumberInput, initial=1)


class RemoveFromOrder(forms.Form):
    product_id = forms.IntegerField(widget=forms.HiddenInput)
    count = forms.IntegerField(widget=forms.NumberInput, initial=1)


class AddToOrderDetail(forms.Form):
    order_id = forms.IntegerField(widget=forms.HiddenInput)


class RemoveFromOrderDetail(forms.Form):
    order_id = forms.IntegerField(widget=forms.HiddenInput)


class RemoveOrderDetail(forms.Form):
    order_id = forms.IntegerField(widget=forms.HiddenInput)


