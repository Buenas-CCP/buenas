from django.contrib.auth import get_user_model
from django.contrib.auth.backends import ModelBackend

Usuario = get_user_model()

class MatriculaBackend(ModelBackend):
    def authenticate(self, request, matricula = None, password = None, **kwargs):
        if matricula is None or password is None:
            return None

        try:
            usuario = Usuario.objects.get(
                matricula_institucional=matricula
            )

        except Usuario.DoesNotExist: 
            return None

        if usuario.check_password(password) and self.user_can_authenticate(usuario):
            return usuario

        return None