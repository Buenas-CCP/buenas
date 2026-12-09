from django.urls import path

from . import views

app_name = "cursos"

# Incluído em buenas/urls.py sob o prefixo "cursos/",
# então os caminhos abaixo são relativos a /cursos/.
# ATENÇÃO: a variável PRECISA se chamar exatamente "urlpatterns".
urlpatterns = [
    # Catálogo (público)             -> /cursos/
    path("", views.ListCursosView.as_view(), name="cursos_list"),
    path("<int:pk>/", views.DetailCursosView.as_view(), name="curso_detail"),
    path(
        "professor/cursos/novo/",
        views.CursoCreateView.as_view(),
        name="curso_criar",
    ),
    path(
        "professor/cursos/<int:curso_pk>/editar/",
        views.CursoUpdateView.as_view(),
        name="curso_editar",
    ),
    path(
        "professor/cursos/<int:curso_pk>/excluir/",
        views.CursoDeleteView.as_view(),
        name="curso_excluir",
    ),
    path(
        "professor/cursos/<int:curso_pk>/modulos/novo/",
        views.ModuloCreateView.as_view(),
        name="modulo_criar",
    ),
    path(
        "professor/cursos/<int:curso_pk>/modulos/<int:modulo_pk>/editar/",
        views.ModuloUpdateView.as_view(),
        name="modulo_editar",
    ),
    path(
        "professor/cursos/<int:curso_pk>/modulos/<int:modulo_pk>/excluir/",
        views.ModuloDeleteView.as_view(),
        name="modulo_excluir",
    ),
    path(
        "<int:curso_id>/matricular/",
        views.matricular_curso_view,
        name="matricular",
    ),
    # Aluno (somente leitura)        -> /cursos/materias/<pk>/
    path("materias/<int:pk>/", views.MateriaAlunoView.as_view(), name="materia_aluno"),
    # Professor                      -> /cursos/professor/...
    path("professor/materias/", views.MinhasMateriasView.as_view(), name="minhas_materias"),
    path("professor/materias/<int:materia_pk>/", views.MateriaDetailView.as_view(), name="materia_detalhe"),
    path("professor/materias/<int:materia_pk>/aulas/nova/", views.AulaCreateView.as_view(), name="aula_criar"),
    path("professor/aulas/<int:aula_pk>/editar/", views.AulaUpdateView.as_view(), name="aula_editar"),
    path("professor/aulas/<int:aula_pk>/excluir/", views.AulaDeleteView.as_view(), name="aula_excluir"),
    path("professor/aulas/<int:aula_pk>/materiais/novo/", views.MaterialCreateView.as_view(), name="material_criar"),
    path("professor/materiais/<int:material_pk>/editar/", views.MaterialUpdateView.as_view(), name="material_editar"),
    path("professor/materiais/<int:material_pk>/excluir/", views.MaterialDeleteView.as_view(), name="material_excluir"),
]
