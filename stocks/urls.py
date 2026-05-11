from django.urls import path
from stocks import views

urlpatterns = [
    path("",                     views.stock_list,   name="stock_list"),
    path("add/",                 views.stock_add,    name="stock_add"),
    path("<uuid:uuid>/",         views.stock_detail, name="stock_detail"),
    path("<uuid:uuid>/edit/",    views.stock_edit,   name="stock_edit"),
    path("<uuid:uuid>/delete/",  views.stock_delete, name="stock_delete"),
]