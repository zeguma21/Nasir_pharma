from django.contrib import admin
from django.urls import path, include
from django.http import HttpResponse
from django.conf import settings
from django.conf.urls.static import static

# =========================
# Simple Home View
# =========================
def home(request):
    return HttpResponse("<h1>Welcome to Nasir Pharma</h1><p><a href='/accounts/login/'>Login Here</a></p>")

# =========================
# URL Patterns
# =========================
urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('accounts.urls')),
    path('companies/', include('companies.urls')),
    path('', home, name='home'),  # Default Home Page
    path('companies/', include('companies.urls')),
    path('customers/', include('customers.urls')),
    path('accounts/', include('accounts.urls')),
    
    path('area/', include('area.urls')),
    path('orders/', include('orders.urls')),





    
]

# =========================
# Static & Media Support
# =========================
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
