from django.contrib import admin

# Register your models here.


from .models import Usuario, Aula, Material, Matricula


@admin.register(Usuario)
class UsuarioAdmin(admin.ModelAdmin):
    list_display = ("id", "usuario", "papel")
    search_fields = ("usuario__username", "usuario__email")
    list_filter = ("papel",)


class MaterialInline(admin.TabularInline):
    model = Material
    extra = 1


@admin.register(Aula)
class AulaAdmin(admin.ModelAdmin):
    list_display = ("id", "titulo", "curso", "ordem")
    search_fields = ("titulo", "descricao")
    list_filter = ("curso",)
    inlines = [MaterialInline]


@admin.register(Material)
class MaterialAdmin(admin.ModelAdmin):
    list_display = ("id", "titulo", "aula")
    search_fields = ("titulo", "descricao")
    list_filter = ("aula__curso",)


@admin.register(Matricula)
class MatriculaAdmin(admin.ModelAdmin):
    list_display = ("id", "aluno", "curso", "data_matricula")
    search_fields = ("aluno__username", "aluno__email", "curso__nome")
    list_filter = ("curso",)
    readonly_fields = ("data_matricula",)
