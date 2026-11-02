from django.contrib import admin

from .models import Curso, Modulo, Aula

# Register your models here.
admin.site.register(Curso)
admin.site.register(Modulo)
admin.site.register(Aula)
