from django.shortcuts import render
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from .models import Company
from .forms import CompanyBasicForm, CompanyContactForm, CompanyAddressForm
from django.urls import reverse

def admin_required(view_func):
    return login_required(user_passes_test(lambda u: u.is_staff)(view_func))

@admin_required
def company_list(request):
    q = request.GET.get('q','').strip()
    typ = request.GET.get('type','all')
    status = request.GET.get('status','all')

    qs = Company.objects.all().order_by('-created_at')
    if q:
        qs = qs.filter(name__icontains=q) | qs.filter(code__icontains=q)
    if typ != 'all':
        qs = qs.filter(company_type=typ)
    if status != 'all':
        qs = qs.filter(status=status)

    context = {
        'companies': qs,
        'q': q,
        'selected_type': typ,
        'selected_status': status,
    }
    return render(request, 'companies/company_list.html', context)

@admin_required
def company_detail(request, pk):
    company = get_object_or_404(Company, pk=pk)
    return render(request, 'companies/company_detail.html', {'company': company})

# Multi-step add (store data in session until final save)
@admin_required
def add_company_step(request, step=1):
    step = int(step)
    session_key = 'company_form_data'
    data = request.session.get(session_key, {})

    if request.method == 'POST':
        if step == 1:
            form = CompanyBasicForm(request.POST, request.FILES)
            if form.is_valid():
                # can't save yet; store cleaned_data (FILES handle)
                # For logo, save temporarily to session is complex; simplest: save file later
                request.session[session_key] = {**data, **form.cleaned_data}
                # store if logo uploaded: save filename in session? we'll handle by re-creating instance later
                # But for simpler approach, save object with commit=False and store PK? We'll collect all and save at the end.
                return redirect(reverse('add_company_step', args=[2]))
        elif step == 2:
            form = CompanyContactForm(request.POST)
            if form.is_valid():
                request.session[session_key] = {**data, **form.cleaned_data}
                return redirect(reverse('add_company_step', args=[3]))
        elif step == 3:
            form = CompanyAddressForm(request.POST)
            if form.is_valid():
                # combine and create Company instance
                combined = {**data, **form.cleaned_data}
                # handle logo separately: if file was in POST FILES earlier, then we didn't persist it
                # Simpler: require logo optional; if logo not set, save without logo
                comp = Company()
                for k,v in combined.items():
                    if hasattr(comp, k):
                        setattr(comp, k, v)
                comp.save()
                # Clear session
                try:
                    del request.session[session_key]
                except KeyError:
                    pass
                return redirect('company_list')
    else:
        # GET: instantiate appropriate blank form, possibly fill from session
        if step == 1:
            form = CompanyBasicForm(initial=data)
        elif step == 2:
            form = CompanyContactForm(initial=data)
        else:
            form = CompanyAddressForm(initial=data)

    return render(request, f'companies/add_company_step{step}.html', {'form': form, 'step': step})


# Create your views here.
@admin_required
def edit_company(request, pk):
    company = get_object_or_404(Company, pk=pk)
    if request.method == 'POST':
        # handle multi-step edit or simple form; for simplicity use base form to edit all
        form = CompanyBasicForm(request.POST, request.FILES, instance=company)
        contact = CompanyContactForm(request.POST, instance=company)
        address = CompanyAddressForm(request.POST, instance=company)
        # if you want separate steps for edit, implement similarly
        if form.is_valid() and contact.is_valid() and address.is_valid():
            form.save()
            contact.save()
            address.save()
            return redirect('company_list')
    else:
        form = CompanyBasicForm(instance=company)
        contact = CompanyContactForm(instance=company)
        address = CompanyAddressForm(instance=company)

    return render(request, 'companies/edit_company.html', {'form': form, 'contact': contact, 'address': address, 'company': company})

@admin_required
def delete_company(request, pk):
    c = get_object_or_404(Company, pk=pk)
    if request.method == 'POST':
        c.delete()
        return redirect('company_list')
    return render(request, 'companies/confirm_delete.html', {'company': c})



from django.shortcuts import render, redirect
from .models import Company
from .forms import CompanyForm

def company_list(request):
    companies = Company.objects.all()
    return render(request, 'companies/company_list.html', {'companies': companies})

def add_company(request):
    if request.method == 'POST':
        form = CompanyForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('company_list')
    else:
        form = CompanyForm()
    return render(request, 'companies/company_form.html', {'form': form})





