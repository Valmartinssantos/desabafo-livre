from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),

    # seu app
    path('', include('posts.urls')),

    # login/logout padrão do Django
    path('accounts/', include('django.contrib.auth.urls')),
     path('admin/', admin.site.urls),
    path('accounts/', include('django.contrib.auth.urls')),  # login pronto
    path('', include('posts.urls')),
]