from django.shortcuts import render,redirect
import random
from user.forms import ContactForm
from .models import Contact
# Create your views here.

def home(request):
    lucky_num=random.randint(100,999)

    context={'lucky_num':lucky_num,'person_age':10}
 
    return render(request,'home.html',context)


def about(request):
    return render(request,'about.html')



def contact(request):
    if request.method == 'POST':
        form=ContactForm(request.POST)
        if form.is_valid():
            # contact=Contact(**form.cleaned_data)
            # contact.save() 
            return redirect('/contact/')

             
    form=ContactForm()
    context={'form':form}
    return render(request,'contact.html',context)