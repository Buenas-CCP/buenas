
from django.contrib import admin

from .models import Aula, Curso, Material, Modulo


class ModuloInline(admin.TabularInline):
    model = Modulo
    extra = 1


class AulaInline(admin.TabularInline):
    model = Aula
    extra = 1


class MaterialInline(admin.TabularInline):
    model = Material
    extra = 1


@admin.register(Curso)
class CursoAdmin(admin.ModelAdmin):
    list_display = ("id", "titulo", "professor", "carga_horaria", "turno", "modalidade")
    search_fields = ("titulo", "descricao", "professor__username")
    list_filter = ("turno", "modalidade")
    inlines = [ModuloInline]


@admin.register(Modulo)
class ModuloAdmin(admin.ModelAdmin):
    list_display = ("id", "titulo", "curso", "ordem")
    search_fields = ("titulo", "curso__titulo")
    list_filter = ("curso",)
    inlines = [AulaInline]


@admin.register(Aula)
class AulaAdmin(admin.ModelAdmin):
    list_display = ("id", "titulo", "modulo", "ordem")
    search_fields = ("titulo", "modulo__titulo")
    list_filter = ("modulo__curso",)
    inlines = [MaterialInline]


@admin.register(Material)
class MaterialAdmin(admin.ModelAdmin):
    list_display = ("id", "titulo", "aula", "arquivo")
    search_fields = ("titulo", "aula__titulo")
    list_filter = ("aula",)