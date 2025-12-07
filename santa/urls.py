from django.urls import path
from .views import gift_lookup

urlpatterns = [
    path("", gift_lookup, name="gift_lookup"),
]
