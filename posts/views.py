from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User

from .models import Post, Comentario


# 📌 FEED PRINCIPAL
def feed(request):
    posts = Post.objects.all().order_by('-data_criacao')

    return render(request, 'posts/feed.html', {
        'posts': posts
    })


# 📌 CRIAR POST
@login_required
def criar_post(request):
    if request.method == "POST":
        conteudo = request.POST.get("conteudo")

        if conteudo and conteudo.strip():  # 🔥 evita posts vazios
            imagem = request.FILES.get("imagem")

            Post.objects.create(
                usuario=request.user,
                conteudo=conteudo,
                imagem=imagem
            )

        return redirect('feed')

    return render(request, 'posts/criar_post.html')


# 💬 COMENTAR EM POST
@login_required
def comentar(request, post_id):
    post = get_object_or_404(Post, id=post_id)

    if request.method == "POST":
        texto = request.POST.get("texto")

        if texto and texto.strip():  # 🔥 evita comentário vazio
            Comentario.objects.create(
                post=post,
                usuario=request.user,
                texto=texto
            )

    return redirect('feed')


# 👤 PERFIL DE USUÁRIO
def perfil(request, username):
    user_profile = get_object_or_404(User, username=username)

    posts = Post.objects.filter(usuario=user_profile).order_by('-data_criacao')

    return render(request, 'posts/perfil.html', {
        'user_profile': user_profile,
        'posts': posts
    })