from django.shortcuts import render, redirect, get_object_or_404
from .models import Town, Sector
from .forms import TownForm, SectorForm

# ---------- Town Views ----------
def town_list(request):
    towns = Town.objects.all()
    return render(request, 'area/town_list.html', {'towns': towns})

def add_town(request):
    if request.method == 'POST':
        form = TownForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('town_list')
    else:
        form = TownForm()
    return render(request, 'area/add_town.html', {'form': form})

def edit_town(request, pk):
    town = get_object_or_404(Town, pk=pk)
    if request.method == 'POST':
        form = TownForm(request.POST, instance=town)
        if form.is_valid():
            form.save()
            return redirect('town_list')
    else:
        form = TownForm(instance=town)
    return render(request, 'area/add_town.html', {'form': form})

def delete_town(request, pk):
    town = get_object_or_404(Town, pk=pk)
    town.delete()
    return redirect('town_list')


# ---------- Sector Views ----------
def sector_list(request):
    sectors = Sector.objects.all()
    return render(request, 'area/sector_list.html', {'sectors': sectors})

def add_sector(request):
    if request.method == 'POST':
        form = SectorForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('sector_list')
    else:
        form = SectorForm()
    return render(request, 'area/add_sector.html', {'form': form})

def edit_sector(request, pk):
    sector = get_object_or_404(Sector, pk=pk)
    if request.method == 'POST':
        form = SectorForm(request.POST, instance=sector)
        if form.is_valid():
            form.save()
            return redirect('sector_list')
    else:
        form = SectorForm(instance=sector)
    return render(request, 'area/add_sector.html', {'form': form})

def delete_sector(request, pk):
    sector = get_object_or_404(Sector, pk=pk)
    sector.delete()
    return redirect('sector_list')
