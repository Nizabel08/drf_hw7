from django.shortcuts import render, get_object_or_404, redirect
from .forms import UsersForm, ContactForm
from .models import *
# Create your views here.

def user_list(request) :
    users = Users.objects.all()
    # print(users)
    return render(request, 'users/user_list.html', {'users': users})


def user_detail(request, pk) :
    user = get_object_or_404(Users, pk = pk)
    return render(request, 'users/user_detail.html', {'user' : user})


def add_user(request) :
    if request.method == 'POST' :
        form = UsersForm(request.POST)
        if form.is_valid() :
            form.save()
            return redirect('user_list')

    else :
        form = UsersForm()

    return render(request, 'users/add_user.html', {'form' : form})

def contact_view(request) :
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid() :
            name = form.cleaned_data['name']
            last_name = form.cleaned_data['last_name']
            email = form.cleaned_data['email']
            message = form.cleaned_data['message']
            return redirect ('thank_you')
    else :
        form = ContactForm
    return render(request, 'message/contact.html', {'form' : form})

def thank_you_view(request):
    return render(request, 'message/thank_you.html')