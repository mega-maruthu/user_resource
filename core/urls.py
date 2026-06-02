from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.bind if hasattr(admin.site, 'bind') else admin.site.urls),
    path('api/', include('api.urls')),
]
