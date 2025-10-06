from django.urls import path
from .views import check_pin

urlpatterns = [
    path('check-pin/', check_pin, name='check_pin'),
]
