from django import forms
from stocks.models import Stock


FUEL_TYPE_CHOICES = [
    ("",         "Select"),
    ("Petrol",   "Petrol"),
    ("Diesel",   "Diesel"),
    ("Electric", "Electric"),
    ("Hybrid",   "Hybrid"),
    ("CNG",      "CNG"),
]

TRANSMISSION_CHOICES = [
    ("",          "Select"),
    ("Manual",    "Manual"),
    ("Automatic", "Automatic"),
]

CNG_LPG_CHOICES = [
    ("",              "Select"),
    ("NA",            "NA"),
    ("Company Fitted","Company Fitted"),
    ("After Market",  "After Market"),
]

STOCK_CATEGORY_CHOICES = [
    ("",        "Select Category"),
    ("offload", "Offload"),
    ("retail",  "Retail"),
]

LEAD_SOURCE_CHOICE = [
    ("", "Select"),
    ("HI", "HI"),
    ("CPT", "CPT"),
    ("Store Walk-in", "Store Walk-in"),
    ("Exchange", "Exchange"),
    ("NCD", "NCD"),
    ("LPP", "LPP"),
    ("Corporate Tie-up", "Corporate Tie-up"),
]

class StockForm(forms.ModelForm):

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["no_of_owner"].required = True

    class Meta:
        model  = Stock
        fields = [
            "vehicle_category", "stock_category", "make",
            "model", "variant", "manufacture_year", "manufacture_month",
            "registration_number", "registration_date", "registration_city",
            "colour", "kilo_meter", "no_of_owner", "fuel_type",
            "transmission_type", "seating_capacity", "insurance",
            "insurance_exp_date", "chassis_number", "engine_number",
            "cng_kit", "lpg_kit", "park_and_sell", "lead_source",
            "purchase_price", "selling_price", "refurbishment_cost",
            "stock_status", "comments",
        ]
        widgets = {
            "vehicle_category":   forms.Select(attrs={"class": "form-select"}),
            "stock_category":     forms.Select(attrs={"class": "form-select"}, choices=STOCK_CATEGORY_CHOICES),
            "stock_status":       forms.Select(attrs={"class": "form-select"}),
            "make":               forms.TextInput(attrs={"class": "form-control"}),
            "model":              forms.TextInput(attrs={"class": "form-control"}),
            "variant":            forms.TextInput(attrs={"class": "form-control"}),
            "registration_number": forms.TextInput(attrs={"class": "form-control"}),
            "registration_date":  forms.DateInput(attrs={"class": "form-control", "type": "date"}),
            "registration_city":  forms.TextInput(attrs={"class": "form-control"}),
            "manufacture_year":   forms.NumberInput(attrs={"class": "form-control"}),
            "manufacture_month":  forms.NumberInput(attrs={"class": "form-control", "min": 1, "max": 12}),
            "colour":             forms.TextInput(attrs={"class": "form-control"}),
            "kilo_meter":         forms.NumberInput(attrs={"class": "form-control"}),
            "no_of_owner":        forms.NumberInput(attrs={"class": "form-control"}),
            "seating_capacity":   forms.NumberInput(attrs={"class": "form-control"}),
            "insurance":          forms.TextInput(attrs={"class": "form-control"}),
            "insurance_exp_date": forms.DateInput(attrs={"class": "form-control", "type": "date"}),
            "chassis_number":     forms.TextInput(attrs={"class": "form-control"}),
            "engine_number":      forms.TextInput(attrs={"class": "form-control"}),
            "cng_kit":            forms.Select(attrs={"class": "form-control"}, choices=CNG_LPG_CHOICES),
            "lpg_kit":            forms.Select(attrs={"class": "form-control"}, choices=CNG_LPG_CHOICES),
            "lead_source":        forms.Select(attrs={"class": "form-control"}, choices=LEAD_SOURCE_CHOICE),
            "purchase_price":     forms.NumberInput(attrs={"class": "form-control"}),
            "selling_price":      forms.NumberInput(attrs={"class": "form-control"}),
            "refurbishment_cost": forms.NumberInput(attrs={"class": "form-control"}),
            "park_and_sell":      forms.CheckboxInput(attrs={"class": "form-check-input"}),
            "comments":           forms.Textarea(attrs={"class": "form-control", "rows": 4}),
            "fuel_type":          forms.Select(attrs={"class": "form-select"}, choices=FUEL_TYPE_CHOICES),
            "transmission_type":  forms.Select(attrs={"class": "form-select"}, choices=TRANSMISSION_CHOICES),
        }