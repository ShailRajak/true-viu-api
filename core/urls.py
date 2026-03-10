from django.contrib import admin
from django.urls import path, include
from .views import home
from rest_framework_simplejwt.views import TokenRefreshView

urlpatterns = [
    path('', home),
    path('admin/', admin.site.urls),
    path('', include('apps.accounts.urls')),
    path('api/token/refresh/', TokenRefreshView.as_view(), name="token_refresh"),
]