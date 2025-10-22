from django.db import models

# ---- Choices ----
COMPANY_TYPES = [
    ('manufacturer', 'Manufacturer'),
    ('distributor', 'Distributor'),
    ('local', 'Local'),
    ('multinational', 'Multinational'),
    ('importer', 'Importer'),
]

STATUS_CHOICES = [
    ('active', 'Active'),
    ('non_active', 'Non-active'),
    ('suspended', 'Suspended'),
]

class Company(models.Model):
    # ---- Basic Info ----
    code = models.CharField(max_length=50, unique=True)
    name = models.CharField(max_length=200)
    short_name = models.CharField(max_length=100, blank=True, null=True)
    company_type = models.CharField(max_length=50, choices=COMPANY_TYPES)

    logo = models.ImageField(upload_to='company_logos/', blank=True, null=True)
    website = models.URLField(blank=True, null=True)

    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='active')

    # ---- Contact Info ----
    primary_contact = models.CharField(max_length=150, blank=True, null=True)
    primary_contact_person = models.CharField(max_length=100, blank=True, null=True)
    designation = models.CharField(max_length=100, blank=True, null=True)

    phone = models.CharField(max_length=30, blank=True, null=True)
    phone_number = models.CharField(max_length=20, blank=True, null=True)

    mobile = models.CharField(max_length=30, blank=True, null=True)
    mobile_number = models.CharField(max_length=20, blank=True, null=True)

    email = models.EmailField(blank=True, null=True)
    email_address = models.EmailField(blank=True, null=True)
    alt_email = models.EmailField(blank=True, null=True)

    fax = models.CharField(max_length=50, blank=True, null=True)
    fax_number = models.CharField(max_length=50, blank=True, null=True)

    # ---- Address Info ----
    address = models.CharField(max_length=200, blank=True, null=True)
    alternative_address = models.CharField(max_length=200, blank=True, null=True)
    city = models.CharField(max_length=100, blank=True, null=True)
    province = models.CharField(max_length=100, blank=True, null=True)
    country = models.CharField(max_length=100, blank=True, null=True)

    # ---- Additional Info ----
    email_field = models.EmailField(blank=True, null=True)
    contact = models.CharField(max_length=15, blank=True, null=True)
    address_field = models.CharField(max_length=200, blank=True, null=True)

    # ---- Auto Timestamps ----
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.code} - {self.name}"

