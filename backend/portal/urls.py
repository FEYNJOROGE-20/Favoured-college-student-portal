from django.urls import path
from .views import get_portal_data, login_user

urlpatterns = [
    path('login/', login_user),
    path('portal-data/', get_portal_data),
]
