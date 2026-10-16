from django.urls import path

from .views import cursos_view, curso_detail_view

app_name = 'cursos'

urlpatterns = [
    path('', cursos_view, name='cursos_list'),
    path('<int:curso_id>/', curso_detail_view, name='curso_detail'),
]
