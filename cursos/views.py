from django.shortcuts import render

CURSOS = [
    {
        "id": 1,
        "Nome": "ENEM",
        "Carga-horária": "80H",
        "Turno": "Matutino",
        "online": True,
        "presencial": False,
    },
    {
        "id": 2,
        "Nome": "Programação em Python",
        "Carga-horária": "60H",
        "Turno": "Vespertino",
        "online": True,
        "presencial": False,
    },
    {
        "id": 3,
        "Nome": "Matemática Básica",
        "Carga-horária": "40H",
        "Turno": "Noturno",
        "online": True,
        "presencial": False,
    },
    {
        "id": 4,
        "Nome": "Desenvolvimento Web",
        "Carga-horária": "100H",
        "Turno": "Matutino",
        "online": True,
        "presencial": False,
    },
    {
        "id": 5,
        "Nome": "Inglês para Iniciantes",
        "Carga-horária": "50H",
        "Turno": "Vespertino",
        "online": True,
        "presencial": True,
    },
    {
        "id": 6,
        "Nome": "Redação",
        "Carga-horária": "30H",
        "Turno": "Noturno",
        "online": True,
        "presencial": True,
    },
    {
        "id": 7,
        "Nome": "História do Brasil",
        "Carga-horária": "45H",
        "Turno": "Matutino",
        "online": True,
        "presencial": False,
    },
]

# Create your views here.
def cursos_view(request):
    return render(
        request=request,
        template_name='cursos/cursos_list.html'
    )