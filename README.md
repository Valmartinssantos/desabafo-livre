# 💬 DesabafoLivre+

Uma aplicação web desenvolvida em Django que permite aos usuários compartilhar pensamentos, desabafos e interagir através de posts e comentários.

---

## 🚀 Funcionalidades

* 👤 Cadastro de usuários
* 🔐 Login e logout
* 📝 Criação de posts
* ✏️ Edição de posts
* 🗑️ Exclusão de posts
* 💬 Sistema de comentários
* 👀 Feed com posts recentes
* 🔒 Proteção de rotas (apenas usuários logados)

---

## 🛠️ Tecnologias utilizadas

* Python
* Django
* HTML5
* CSS3
* SQLite (banco padrão)

---

## 📂 Estrutura do projeto

```
DESABAFOLIVRE2/
│
├── core/
│   ├── core/
│   │   ├── settings.py
│   │   ├── urls.py
│   │
│   ├── posts/
│   │   ├── models.py
│   │   ├── views.py
│   │   ├── urls.py
│   │   ├── templates/
│   │       ├── posts/
│   │           ├──Cadastro.html
│   │           ├──confrimar_delete.html
│   │           ├──editar_post.html
│   │           ├── feed.html
│   │           ├── cadastro.html
│   │           ├── login.html
│   │           ├── criar_post.html
│   │       ├── registration/
│   │           ├──login.html
│   │
│   ├── manage.py
```

---

## ⚙️ Como rodar o projeto

### 1. Clonar o repositório

```bash
git clone https://github.com/seu-usuario/desabafolivre.git
cd desabafolivre
```

---

### 2. Criar ambiente virtual

```bash
python -m venv venv
```

Ativar no Windows:

```bash
venv\Scripts\activate
```

---

### 3. Instalar dependências

```bash
pip install django
```

---

### 4. Rodar migrações

```bash
python manage.py migrate
```

---

### 5. Criar superusuário (opcional)

```bash
python manage.py createsuperuser
```

---

### 6. Rodar servidor

```bash
python manage.py runserver
```

Acesse no navegador:

```
http://127.0.0.1:8000/
```

---

## 🔐 Rotas principais

* `/` → Feed
* `/login/` → Login
* `/cadastro/` → Criar conta
* `/logout/` → Sair
* `/post/novo/` → Criar post

---

## 💡 Melhorias futuras

* ❤️ Sistema de curtidas/reação
* 👤 Perfil com foto
* 📱 Layout responsivo
* 🔔 Notificações
* 🌙 Modo escuro

---

## 📄 Licença

Este projeto é de uso livre para fins acadêmicos e de aprendizado.
