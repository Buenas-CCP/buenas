from django.urls import path

from .views import cursos_view

app_name = 'cursos'

urlpatterns = [
    path('', cursos_view, name='cursos_list')
]
