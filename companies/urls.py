from django.urls import path
from . import views

urlpatterns = [
    path('', views.company_list, name='company_list'),
    path('add/step/<int:step>/', views.add_company_step, name='add_company_step'),
    path('add/', views.add_company_step, {'step':1}, name='add_company'),  # convenience
    path('<int:pk>/', views.company_detail, name='company_detail'),
    path('<int:pk>/edit/', views.edit_company, name='edit_company'),
    path('<int:pk>/delete/', views.delete_company, name='delete_company'),
    path('<int:pk>/', views.company_detail, name='company_detail'),
    path('', views.company_list, name='company_list'),
    path('add/', views.add_company, name='add_company'),
]
