from django.urls import path
from . import views

urlpatterns = [
    path('', views.feed, name='feed'),
    path('novo/', views.criar_post, name='criar_post'),
    path('comentar/<int:post_id>/', views.comentar, name='comentar'),
]