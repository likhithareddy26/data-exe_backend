# from django.contrib import admin
# from django.urls import path, include

# urlpatterns = [
#     path('admin/', admin.site.urls),
#     path('api/v1/', include('core.urls')),
# ]
from django.contrib import admin
from django.urls import path, include
from django.http import JsonResponse

# Default root response
def root_view(request):
    return JsonResponse({
        "message": "Welcome to Data Extraction Backend API",
        "docs": "/api/v1/health/"
    })

urlpatterns = [
    path('', root_view),  # 👈 Fixes 404 for base URL
    path('admin/', admin.site.urls),
    path('api/v1/', include('core.urls')),
]
