from django.db import models
import uuid


class Stock(models.Model):

    VEHICLE_CATEGORY_CHOICES = [
        ("private",    "Private"),
        ("commercial", "Commercial"),
    ]

    STOCK_CATEGORY_CHOICES = [
        ("offload", "Offload"),
        ("retail",  "Retail"),
    ]
    STOCK_STATUS_CHOICES = [
        ("in_stock", "In Stock"),
        ("sold",     "Sold"),
        ("booked",   "Booked"),
        ("pending",  "Pending"),
    ]

    uuid                     = models.UUIDField(default=uuid.uuid4, unique=True, editable=False)
    stock_status             = models.CharField(max_length=255, default="in_stock",choices=STOCK_STATUS_CHOICES, db_index=True)
    dealer_id                = models.PositiveBigIntegerField(db_index=True)
    procurement_executive_id = models.PositiveBigIntegerField(null=True, blank=True, db_index=True)
    vehicle_category         = models.CharField(max_length=20, choices=VEHICLE_CATEGORY_CHOICES, db_index=True)
    stock_category           = models.CharField(max_length=20, choices=STOCK_CATEGORY_CHOICES)
    make                     = models.CharField(max_length=255, db_index=True)
    model                    = models.CharField(max_length=255, db_index=True)
    variant                  = models.CharField(max_length=255, null=True, blank=True)
    registration_number      = models.CharField(max_length=255, null=True, blank=True, db_index=True)
    registration_date        = models.DateField(null=True, blank=True)
    registration_city        = models.CharField(max_length=255, null=True, blank=True)
    manufacture_year         = models.PositiveSmallIntegerField()
    manufacture_month        = models.PositiveSmallIntegerField()
    manufacture_date         = models.DateField(null=True, blank=True)
    colour                   = models.CharField(max_length=255, null=True, blank=True)
    kilo_meter               = models.PositiveIntegerField(null=True, blank=True)
    no_of_owner              = models.PositiveSmallIntegerField(null=True, blank=True)
    insurance                = models.CharField(max_length=255, null=True, blank=True)
    insurance_exp_date       = models.DateField(null=True, blank=True)
    chassis_number           = models.CharField(max_length=255, null=True, blank=True)
    engine_number            = models.CharField(max_length=255, null=True, blank=True)
    fuel_type                = models.CharField(max_length=255, null=True, blank=True, db_index=True)
    cng_kit                  = models.CharField(max_length=100, null=True, blank=True)
    lpg_kit                  = models.CharField(max_length=255, null=True, blank=True)
    comments                 = models.TextField(null=True, blank=True)
    park_and_sell            = models.BooleanField(default=False)
    transmission_type        = models.CharField(max_length=255, null=True, blank=True)
    seating_capacity         = models.PositiveSmallIntegerField(null=True, blank=True)
    lead_source              = models.CharField(max_length=255, null=True, blank=True)
    purchase_price           = models.PositiveIntegerField(null=True, blank=True)
    selling_price            = models.PositiveIntegerField(null=True, blank=True)
    refurbishment_cost       = models.PositiveIntegerField(null=True, blank=True)
    created_at               = models.DateTimeField(auto_now_add=True, db_index=True)
    updated_at               = models.DateTimeField(auto_now=True, db_index=True)

    class Meta:
        db_table = "stocks"
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.make} {self.model} — {self.registration_number or 'No Reg'}"