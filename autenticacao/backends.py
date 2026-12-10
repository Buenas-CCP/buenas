from django.contrib.auth import get_user_model
from django.contrib.auth.backends import ModelBackend
from django.db.models import Q

Usuario = get_user_model()


class MatriculaBackend(ModelBackend):
    def authenticate(self, request, matricula=None, password=None, **kwargs):
        if matricula is None or password is None:
            return None

        try:
            usuario = Usuario.objects.get(
                Q(matricula_institucional=matricula)
                | Q(username=matricula)
                | Q(email__iexact=matricula)
            )
        except (Usuario.DoesNotExist, Usuario.MultipleObjectsReturned):
            return None

        if usuario.check_password(password) and self.user_can_authenticate(usuario):
            return usuario

        return None