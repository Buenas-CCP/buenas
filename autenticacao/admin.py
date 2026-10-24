from django.contrib.auth.admin import UserAdmin
from django.contrib import admin

from .models import Usuario

# Register your models here.
@admin.register(Usuario)
class UsuarioAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (("Papel", {"fields": ("papel",)}),)
    list_display = ("username", "email", "papel", "is_staff")