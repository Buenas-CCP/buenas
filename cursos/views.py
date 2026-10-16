from django.shortcuts import render

CURSOS = [
    {
        "id": 1,
        "nome": "ENEM",
        "descricao": "Preparação completa para as principais áreas do exame.",
        "carga_horaria": "80H",
        "turno": "Matutino",
        "online": True,
        "presencial": False,
    },
    {
        "id": 2,
        "nome": "Programação em Python",
        "descricao": "Aprenda a programar em Python, uma das linguagens mais populares do mercado.",
        "carga_horaria": "60H",
        "turno": "Vespertino",
        "online": True,
        "presencial": False,
    },
    {
        "id": 3,
        "nome": "Matemática Básica",
        "descricao": "Estude os fundamentos da matemática com um professor experiente.",
        "carga_horaria": "40H",
        "turno": "Noturno",
        "online": True,
        "presencial": False,
    },
    {
        "id": 4,
        "nome": "Desenvolvimento Web",
        "descricao": "Aprenda a criar sites e aplicações web com HTML, CSS e JavaScript.",
        "carga_horaria": "100H",
        "turno": "Matutino",
        "online": True,
        "presencial": False,
    },
    {
        "id": 5,
        "nome": "Inglês para Iniciantes",
        "descricao": "Curso de inglês básico para iniciantes, com foco em conversação.",
        "carga_horaria": "50H",
        "turno": "Vespertino",
        "online": True,
        "presencial": True,
    },
    {
        "id": 6,
        "nome": "Redação",
        "descricao": "Aprenda técnicas de escrita e melhore sua redação para concursos e vestibulares.",
        "carga_horaria": "30H",
        "turno": "Noturno",
        "online": True,
        "presencial": True,
    },
    {
        "id": 7,
        "nome": "História do Brasil",
        "descricao": "Estude a história do Brasil desde o período colonial até os dias atuais.",
        "carga_horaria": "45H",
        "turno": "Matutino",
        "online": True,
        "presencial": False,
    },
]

# Create your views here.
def cursos_view(request):
    return render(
        request=request,
        template_name='cursos/cursos_list.html',
        context={'cursos': CURSOS}
    )

def curso_detail_view(request, curso_id):
    curso = None

    for c in CURSOS:
        if c["id"] == curso_id:
            curso = c

    return render(
        request=request,
        template_name='cursos/detalhe_curso.html',
        context={'curso': curso}
    )