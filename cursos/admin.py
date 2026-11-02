from django.contrib import admin

from .models import Curso, Modulo, Aula

# Register your models here.

from .models import Curso
from core.models import Aula


class AulaInline(admin.TabularInline):
    model = Aula
    extra = 1


@admin.register(Curso)
class CursoAdmin(admin.ModelAdmin):
    list_display = ("id", "nome", "carga_horaria", "turno", "online")
    search_fields = ("nome", "descricao")
    list_filter = ("turno", "online")
    inlines = [AulaInline]
