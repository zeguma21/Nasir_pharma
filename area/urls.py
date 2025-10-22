from django.urls import path
from . import views

urlpatterns = [
    path('towns/', views.town_list, name='town_list'),
    path('towns/add/', views.add_town, name='add_town'),
    path('towns/edit/<int:pk>/', views.edit_town, name='edit_town'),
    path('towns/delete/<int:pk>/', views.delete_town, name='delete_town'),

    path('sectors/', views.sector_list, name='sector_list'),
    path('sectors/add/', views.add_sector, name='add_sector'),
    path('sectors/edit/<int:pk>/', views.edit_sector, name='edit_sector'),
    path('sectors/delete/<int:pk>/', views.delete_sector, name='delete_sector'),
]
