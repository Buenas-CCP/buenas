from django.contrib import admin

from .models import Matricula


@admin.register(Matricula)
class MatriculaAdmin(admin.ModelAdmin):
    list_display = ("aluno", "curso", "data_matricula")
    list_filter = ("curso",)
    search_fields = ("aluno__username", "aluno__first_name", "curso__titulo")
