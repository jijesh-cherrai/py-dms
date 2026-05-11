from django.contrib import admin
from stocks.models import Stock


@admin.register(Stock)
class StockAdmin(admin.ModelAdmin):
    list_display  = [
        "id", "make", "model", "variant",
        "registration_number", "manufacture_year",
        "stock_status", "selling_price", "created_at"
    ]
    list_filter   = ["stock_status", "make", "vehicle_category", "fuel_type"]
    search_fields = ["make", "model", "registration_number", "chassis_number"]
    ordering      = ["-created_at"]