from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import Aluno, Professor, Usuario


@admin.register(Usuario)
class UsuarioAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ("Dados institucionais", {
            "fields": (
                "papel",
                "matricula_institucional",
            )
        }),
    )

    list_display = (
        "username",
        "matricula_institucional",
        "email",
        "papel",
        "is_staff",
    )


admin.site.register(Aluno)
admin.site.register(Professor)
