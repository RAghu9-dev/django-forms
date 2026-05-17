from django import forms
from .models import Contact
#! forms
# class ContactForm(forms.Form):
#     name = forms.CharField(max_length=100)
#     age = forms.IntegerField()
#     gender = forms.CharField(max_length=100)
#     comment=forms.CharField(max_length=1000000)


# !model forms
class ContactForm(forms.ModelForm):
    class Meta:
        model=Contact
        fields=["name","age"]
