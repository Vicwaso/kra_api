from django.contrib import admin
from django.urls import path, include
from django.http import JsonResponse


# Optional root endpoint for quick testing
def home(request):
    return JsonResponse({
        "message": "KRA PIN Checker API is running ✅",
        "endpoints": ["/api/check-pin/"]
    })


urlpatterns = [
    path('', home, name='home'),                 # Root URL (optional)
    path('admin/', admin.site.urls),             # Admin panel
    path('api/', include('checker.urls')),       # Include routes from checker app
]
