from django.shortcuts import render

# Create your views here.

def home(request):
    return render(request, 'core/home.html')

def login_view(request):
    # Apenas interface: a autenticação será implementada em outra issue.
    return render(request, 'contas/login.html')
 
 
def cadastro_view(request):
    # Apenas interface: a criação de usuário será implementada em outra issue.
    return render(request, 'contas/cadastro.html')
