
from django.contrib import admin

from .models import Aula, Curso, Materia, Material, Modulo


class SomenteSuperusuarioAdmin(admin.ModelAdmin):
    def has_add_permission(self, request):
        return request.user.is_superuser

    def has_change_permission(self, request, obj=None):
        return request.user.is_superuser

    def has_delete_permission(self, request, obj=None):
        return request.user.is_superuser

    def has_view_permission(self, request, obj=None):
        return request.user.is_superuser


class ModuloInline(admin.TabularInline):
    model = Modulo
    extra = 1


class MateriaInline(admin.TabularInline):
    model = Materia
    extra = 1


class MaterialInline(admin.TabularInline):
    model = Material
    extra = 1


@admin.register(Curso)
class CursoAdmin(SomenteSuperusuarioAdmin):
    list_display = (
        "id",
        "titulo",
        "professor",
        "carga_horaria",
        "turno",
        "modalidade",
    )
    search_fields = ("titulo", "descricao", "professor__username")
    list_filter = ("turno", "modalidade", "professor")
    inlines = [ModuloInline]


@admin.register(Modulo)
class ModuloAdmin(SomenteSuperusuarioAdmin):
    list_display = ("id", "titulo", "curso", "ordem")
    search_fields = ("titulo", "curso__titulo")
    list_filter = ("curso",)
    inlines = [MateriaInline]


@admin.register(Materia)
class MateriaAdmin(SomenteSuperusuarioAdmin):
    list_display = ("id", "nome", "modulo", "professor", "ordem")
    search_fields = ("nome", "modulo__titulo", "professor__username")
    list_filter = ("professor",)

    def formfield_for_foreignkey(self, db_field, request, **kwargs):
        if db_field.name == "professor":
            kwargs["queryset"] = db_field.remote_field.model.objects.filter(
                papel="professor"
            )
        return super().formfield_for_foreignkey(db_field, request, **kwargs)


@admin.register(Aula)
class AulaAdmin(admin.ModelAdmin):
    list_display = ("id", "titulo", "materia", "ordem")
    search_fields = ("titulo", "materia__nome")
    list_filter = ("materia__modulo__curso",)
    inlines = [MaterialInline]


@admin.register(Material)
class MaterialAdmin(admin.ModelAdmin):
    list_display = ("id", "titulo", "aula", "arquivo")
    search_fields = ("titulo", "aula__titulo")
    list_filter = ("aula",)