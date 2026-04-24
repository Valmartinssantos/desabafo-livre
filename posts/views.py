from django.contrib.auth.models import User
from django.contrib import messages
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from .models import Post, Comentario  # ajuste conforme seus models

def cadastro(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        password2 = request.POST.get("password2")

        if not username or not password or not password2:
            messages.error(request, "Preencha todos os campos")
            return redirect('cadastro')

        if password != password2:
            messages.error(request, "As senhas não coincidem")
            return redirect('cadastro')

        if len(password) < 8:
            messages.error(request, "A senha deve ter pelo menos 8 caracteres")
            return redirect('cadastro')

        if password.isdigit():
            messages.error(request, "A senha não pode conter apenas números")
            return redirect('cadastro')

        if not any(c.isupper() for c in password):
            messages.error(request, "A senha deve ter pelo menos uma letra maiúscula")
            return redirect('cadastro')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Usuário já existe")
            return redirect('cadastro')

        user = User.objects.create_user(username=username, password=password)
        login(request, user)
        return redirect('feed')

    return render(request, 'posts/cadastro.html')

@login_required
def feed(request):
    posts = Post.objects.all().order_by('-data_criacao')
    return render(request, 'posts/feed.html', {
        'posts': posts,
        'user': request.user,  # adicione esta linha
    })

@login_required
def criar_post(request):
    if request.method == "POST":
        conteudo = request.POST.get("conteudo")
        imagem = request.FILES.get("imagem")
        Post.objects.create(usuario=request.user, conteudo=conteudo, imagem=imagem)
        return redirect('feed')
    return render(request, 'posts/criar_post.html')

@login_required
def editar_post(request, post_id):
    post = get_object_or_404(Post, id=post_id, usuario=request.user)
    if request.method == "POST":
        post.conteudo = request.POST.get("conteudo")
        post.save()
        return redirect('feed')
    return render(request, 'posts/editar_post.html', {'post': post})

@login_required
def deletar_post(request, post_id):
    post = get_object_or_404(Post, id=post_id, usuario=request.user)
    if request.method == "POST":
        post.delete()
        return redirect('feed')
    return render(request, 'posts/confirmar_delete.html', {'post': post})

@login_required
def comentar(request, post_id):
    if request.method == "POST":
        post = get_object_or_404(Post, id=post_id)
        texto = request.POST.get("texto")
        if texto:
            Comentario.objects.create(post=post, usuario=request.user, texto=texto)
    return redirect('feed')