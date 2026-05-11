from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from stocks.models import Stock
from pprint import pprint

def login_view(request):
    if request.user.is_authenticated:
        return redirect("dashboard")

    if request.method == "POST":
        username = request.POST["username"]
        password = request.POST["password"]
        user     = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect("dashboard")
        else:
            messages.error(request, "Invalid username or password.")

    return render(request, "users/login.html")


def logout_view(request):
    logout(request)
    return redirect("login")


@login_required
def dashboard(request):
    total_stocks = Stock.objects.count()
    available_stocks = Stock.objects.filter(stock_status="in_stock").count()
    sold_stocks = Stock.objects.filter(stock_status="sold").count()
    recent_stocks = Stock.objects.only(
        "uuid", "make", "model", "variant",
        "registration_number", "selling_price",
        "stock_status", "created_at"
    ).order_by("-created_at")[:10]
    return render(request, "users/dashboard.html",{
        "total_stocks":total_stocks,
        "available_stocks":available_stocks,
        "sold_stocks" : sold_stocks,
        "recent_stocks":recent_stocks
    })