from django.shortcuts import render, redirect, get_object_or_404
from .models import User, Phone
from .forms import UserForm, PhoneForm

def user_list(request):
    users = User.objects.all()
    return render(request, "number_app/user_list.html", {"users": users})

def user_create(request):
    if request.method == "POST":
        form = UserForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("user_list")
    else:
        form = UserForm()
    return render(request, "number_app/user_form.html", {"form": form})

def user_update(request, pk):
    user = get_object_or_404(User, pk=pk)
    if request.method == "POST":
        form = UserForm(request.POST, instance=user)
        if form.is_valid():
            form.save()
            return redirect("user_list")
    else:
        form = UserForm(instance=user)
    return render(request, "number_app/user_form.html", {"form": form})

def user_delete(request, pk):
    user = get_object_or_404(User, pk=pk)
    user.delete()
    return redirect("user_list")



def phone_list(request):
    phones = Phone.objects.select_related("user").all()
    return render(request, "number_app/phone_list.html", {"phones": phones})

def phone_create(request):
    if request.method == "POST":
        form = PhoneForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("phone_list")
    else:
        form = PhoneForm()
    return render(request, "number_app/phone_form.html", {"form": form})

def phone_update(request, pk):
    phone = get_object_or_404(Phone, pk=pk)
    if request.method == "POST":
        form = PhoneForm(request.POST, instance=phone)
        if form.is_valid():
            form.save()
            return redirect("phone_list")
    else:
        form = PhoneForm(instance=phone)
    return render(request, "number_app/phone_form.html", {"form": form})

def phone_delete(request, pk):
    phone = get_object_or_404(Phone, pk=pk)
    phone.delete()
    return redirect("phone_list")

def home(request):
    return render(request, "number_app/home.html")

