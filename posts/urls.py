from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    # FEED
    path('', views.feed, name='feed'),

    # POSTS
    path('post/novo/', views.criar_post, name='criar_post'),
    path('post/editar/<int:post_id>/', views.editar_post, name='editar_post'),
    path('post/deletar/<int:post_id>/', views.deletar_post, name='deletar_post'),

    # COMENTÁRIOS
    path('post/<int:post_id>/comentar/', views.comentar, name='comentar'),

    # AUTENTICAÇÃO
    path('login/', auth_views.LoginView.as_view(template_name='posts/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),

    # CADASTRO
    path('cadastro/', views.cadastro, name='cadastro'),
]