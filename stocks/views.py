from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.contrib import messages
from django.db.models import Q
from stocks.models import Stock
from stocks.forms import StockForm


@login_required
def stock_list(request):
    query  = request.GET.get("q", "")
    status = request.GET.get("status", "")
    make   = request.GET.get("make", "")

    stocks = Stock.objects.only(
        "uuid", "make", "model", "variant",
        "registration_number", "manufacture_year",
        "kilo_meter", "fuel_type", "selling_price",
        "stock_status"
    )

    if query:
        stocks = stocks.filter(
            Q(make__icontains=query)                |
            Q(model__icontains=query)               |
            Q(manufacture_year=query)               |
            Q(registration_number__icontains=query)
        )
    if status:
        stocks = stocks.filter(stock_status=status)
    if make:
        stocks = stocks.filter(make__icontains=make)

    paginator = Paginator(stocks, 25)
    page      = request.GET.get("page", 1)
    stocks    = paginator.get_page(page)
    makes     = Stock.objects.values_list(
        "make", flat=True
    ).distinct().order_by("make")

    return render(request, "stocks/list.html", {
        "stocks": stocks,
        "query":  query,
        "status": status,
        "make":   make,
        "makes":  makes,
    })


@login_required
def stock_detail(request, uuid):
    stock = get_object_or_404(Stock, uuid=uuid)
    return render(request, "stocks/detail.html", {"stock": stock})


@login_required
def stock_add(request):
    if request.method == "POST":
        form = StockForm(request.POST)
        if form.is_valid():
            stock = form.save(commit=False)
            stock.dealer_id = 1
            stock.save()
            messages.success(request, "Stock added successfully!")
            return redirect("stock_list")
    else:
        form = StockForm()
    return render(request, "stocks/form.html", {"form": form, "action": "Add"})


@login_required
def stock_edit(request, uuid):
    stock = get_object_or_404(Stock, uuid=uuid)
    if request.method == "POST":
        form = StockForm(request.POST, instance=stock)
        if form.is_valid():
            form.save()
            messages.success(request, "Stock updated successfully!")
            return redirect("stock_list")
    else:
        form = StockForm(instance=stock)
    return render(request, "stocks/form.html", {"form": form, "action": "Edit", "stock": stock})


@login_required
def stock_delete(request, uuid):
    stock = get_object_or_404(Stock, uuid=uuid)
    if request.method == "POST":
        stock.delete()
        messages.success(request, "Stock deleted successfully!")
        return redirect("stock_list")
    return render(request, "stocks/detail.html", {"stock": stock})