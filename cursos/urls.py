
from django.urls import path

from .views import (
    cursos_view,
    curso_detail_view,
    matricular_curso_view,
)

app_name = 'cursos'

urlpatterns = [
    path('', cursos_view, name='cursos_list'),
    path('<int:curso_id>/', curso_detail_view, name='curso_detail'),
    path(
        '<int:curso_id>/matricular/',
        matricular_curso_view,
        name='matricular',
    ),
]
