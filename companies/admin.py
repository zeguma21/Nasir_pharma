from django.contrib import admin
from .models import Company

@admin.register(Company)
class CompanyAdmin(admin.ModelAdmin):
    list_display = ('code','name','company_type','primary_contact','status')
    search_fields = ('code','name')
    list_filter = ('company_type','status')

# Register your models here.
