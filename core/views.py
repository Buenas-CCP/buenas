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

def painel(request):
    # Dados fixos, apenas para a interface.
    cursos = [
        {"titulo": "Python do Zero", "professor": "Ana Souza",
         "progresso": 72, "aulas_concluidas": 18, "aulas_total": 25},
        {"titulo": "Django na Prática", "professor": "Carlos Lima",
         "progresso": 40, "aulas_concluidas": 10, "aulas_total": 25},
        {"titulo": "HTML e CSS Moderno", "professor": "Marina Alves",
         "progresso": 100, "aulas_concluidas": 20, "aulas_total": 20},
    ]

    context = {
        "usuario": {"nome": "Maria Silva"},
        "cursos": cursos,
        "resumo": [
            {"rotulo": "Cursos", "valor": len(cursos),
             "descricao": "matrículas ativas."},
            {"rotulo": "Aulas concluídas",
             "valor": sum(c["aulas_concluidas"] for c in cursos),
             "descricao": "somando todos os cursos."},
            {"rotulo": "Progresso médio",
             "valor": f"{sum(c['progresso'] for c in cursos) // len(cursos)}%",
             "descricao": "média entre os cursos."},
        ],
    }
    return render(request, "contas/painel.html", context)
