from django.shortcuts import render, redirect
from app.models import Customuser, Logomarca

# Login
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout

# Create your views here.

## cadastro e login

def entrar(request):
    if request.method == 'POST':
        username = request.POST.get('nome')
        password = request.POST.get('senha')

        user = authenticate(request, username=username, password=password)

        print(user)

        if user is not None and user.is_staff:
            login(request, user)
            return redirect('dashboard')
        elif user is not None and not user.is_staff:
            login(request, user)
            return redirect('home')
        else:
            return render(request, 'login.html', {'error': 'Usuário ou senha inválidos.'})
    return render(request, 'login.html')

def cadastro(request):
    if request.method == 'POST':
        nome = request.POST.get('nome')
        cpf = request.POST.get('cpf')
        email = request.POST.get('email')
        senha = request.POST.get('senha')

        Customuser.salvar(username=nome, cpf=cpf, email=email, password=senha)
        return render(request, 'login.html')
    return render(request, 'cadastro.html')

### edição de usuairo pra admin(recurso de staff)
def editar_usuario(request, id):
    user = Customuser.objects.get(id=id)
    if request.method == 'POST':
        user.username = request.POST.get('nome')
        user.email = request.POST.get('email')
        user.cpf = request.POST.get('cpf')
        user.set_password(request.POST.get('senha'))
        user.is_staff = 1
        user.save()
        return redirect('entrar')
    return render(request, 'editar_usuario(temporario).html', {'user': user})
###

@login_required(login_url='entrar')
def sair(request):
    logout(request)
    return redirect('entrar')

## home e dashboard

@login_required(login_url='entrar')
def home(request):
    Logomarcas = Logomarca.listar()
    return render(request, 'home.html', {'logomarcas': Logomarcas})

@login_required(login_url='entrar')
def dashboard(request):
    Logomarcas = Logomarca.listar()
    return render(request, 'dashboard.html', {'logomarcas': Logomarcas})

## CRUD de logomarcas

def votar_logomarca(request, id):
    if request.user.is_authenticated:
        if not request.user.status_voto:  # supondo que você tenha um campo no User
            Logomarca.votar(id)
            request.user.status_voto = True
            request.user.save()
            return redirect('home')
    return render(request, 'home.html')

def logomarca_cadastro(request):
    if request.method == 'POST':
        descricao = request.POST.get('descricao')
        imagem = request.FILES.get('imagem')
        print(descricao, imagem)
        Logomarca.salvar(descricao=descricao, imagem=imagem)
        return redirect('dashboard')
    return render(request, 'dashboard.html')

def editar_logomarca(request, id):
    logomarca = Logomarca.objects.get(id=id)
    if request.method == 'POST':
        descricao = request.POST.get('descricao')
        imagem = request.FILES.get('imagem')
        Logomarca.editar(id=id, descricao=descricao, imagem=imagem)
        return redirect('dashboard')
    return render(request, 'editar_logomarca.html', {'logomarca': logomarca}, {'id': id})

def listar_logomarcas(request):
    Logomarcas = Logomarca.listar()
    return render(request, 'listar_logomarcas.html', {'logomarcas': Logomarcas})

def deletar_logomarca(request, id):
    Logomarca.objects.get(id=id).delete()
    return redirect('dashboard')