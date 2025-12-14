from django.shortcuts import render, redirect
from .models import *
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required


# Create your views here.
@login_required(login_url="/login/")
def receipes(request):
    if request.method == "POST":
        data = request.POST
        name = data.get("name")
        description = data.get("description")
        price = data.get("price")

        Receipe.objects.create(name=name, description=description, price=price)

        return redirect("/receipe/")

    queryset = Receipe.objects.all()

    # search functionality
    if request.method == "GET" and request.GET.get("search"):
        queryset = queryset.filter(name__icontains=request.GET.get("search"))

    context = {"receipes": queryset}
    return render(request, "index.html", context)


@login_required(login_url="/login/")
def update(request, id):
    queryset = Receipe.objects.get(id=id)

    if request.method == "POST":
        data = request.POST
        name = data.get("name")
        description = data.get("description")
        price = data.get("price")

        queryset.name = name
        queryset.description = description
        queryset.price = price

        queryset.save()

        return redirect("/receipe/")

    context = {"receipe": queryset}
    return render(request, "update.html", context)


@login_required(login_url="/login/")
def delete(request, id):
    queryset = Receipe.objects.get(id=id)
    queryset.delete()
    return redirect("/receipe/")


def register(request):
    if request.method == "POST":
        data = request.POST
        first_name = data.get("first_name")
        last_name = data.get("last_name")
        username = data.get("username")
        password = data.get("password")

        if User.objects.filter(username=username).exists():
            messages.warning(request, "Username already exists")
            return redirect("/register/")

        user = User.objects.create(
            first_name=first_name, last_name=last_name, username=username
        )
        user.set_password(password)
        user.save()
        messages.success(request, "Account created successfully.")
        return redirect("/register/")

    return render(request, "register.html")


def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        if not User.objects.filter(username=username).exists():
            messages.warning(request, "Invalid Username")
            return redirect("/login/")

        user = authenticate(request, username=username, password=password)

        if user is None:
            messages.warning(request, "Invalid Password")
            return redirect("/login/")
        else:
            login(request, user)
            return redirect("/receipe/")

    return render(request, "login.html")


def logout_view(request):
    logout(request)
    return redirect("/login/")


