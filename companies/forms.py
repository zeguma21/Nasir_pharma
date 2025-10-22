from django import forms
from .models import Company


class CompanyBasicForm(forms.ModelForm):
    class Meta:
        model = Company
        fields = ['code', 'name', 'short_name', 'company_type', 'logo', 'website', 'status']
        widgets = {
            'code': forms.TextInput(attrs={'class': 'input', 'placeholder': 'Company code'}),
            'name': forms.TextInput(attrs={'class': 'input', 'placeholder': 'Company name'}),
            'short_name': forms.TextInput(attrs={'class': 'input', 'placeholder': 'Short name'}),
            'website': forms.URLInput(attrs={'class': 'input', 'placeholder': 'https://'}),
        }


class CompanyContactForm(forms.ModelForm):
    class Meta:
        model = Company
        fields = ['primary_contact', 'designation', 'phone', 'mobile', 'email', 'alt_email', 'fax']
        widgets = {
            k: forms.TextInput(attrs={'class': 'input', 'placeholder': v})
            for k, v in {
                'primary_contact': 'Primary contact person',
                'designation': 'Designation',
                'phone': 'Phone',
                'mobile': 'Mobile',
                'email': 'Email',
                'alt_email': 'Alt Email',
                'fax': 'Fax',
            }.items()
        }


class CompanyAddressForm(forms.ModelForm):
    class Meta:
        model = Company
        fields = ['address', 'city', 'province', 'country']
        widgets = {
            'address': forms.Textarea(attrs={'class': 'input', 'rows': 2, 'placeholder': 'Address'}),
            'city': forms.TextInput(attrs={'class': 'input', 'placeholder': 'City'}),
            'province': forms.TextInput(attrs={'class': 'input', 'placeholder': 'Province'}),
            'country': forms.TextInput(attrs={'class': 'input', 'placeholder': 'Country'}),
        }


class CompanyForm(forms.ModelForm):
    class Meta:
        model = Company
        fields = ['name', 'email', 'contact', 'address', 'logo']







