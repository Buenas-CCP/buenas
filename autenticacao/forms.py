from django import forms
from django.contrib.auth.forms import PasswordChangeForm
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError

from core.forms import BootstrapFormMixin

from .models import Usuario, gerar_matricula_institucional


class PerfilForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = Usuario
        fields = ('first_name', 'last_name', 'email')


class CadastroForm(BootstrapFormMixin, forms.ModelForm):
    nome = forms.CharField(
        label="Nome",
        max_length=150,
        widget=forms.TextInput(attrs={"autocomplete": "name"}),
    )
    senha = forms.CharField(
        label="Senha",
        strip=False,
        widget=forms.PasswordInput(attrs={"autocomplete": "new-password"}),
    )
    confirmar_senha = forms.CharField(
        label="Confirmar senha",
        strip=False,
        widget=forms.PasswordInput(attrs={"autocomplete": "new-password"}),
    )

    class Meta:
        model = Usuario
        fields = ("username", "email", "papel")
        labels = {
            "username": "Usuário",
            "papel": "Eu sou",
        }
        error_messages = {
            "username": {
                "unique": "Este nome de usuário já está em uso.",
            },
        }
        widgets = {
            "username": forms.TextInput(attrs={"autocomplete": "username"}),
            "email": forms.EmailInput(attrs={"autocomplete": "email"}),
            "papel": forms.RadioSelect,
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.order_fields(
            ("nome", "username", "email", "papel", "senha", "confirmar_senha")
        )

    def clean_email(self):
        email = self.cleaned_data["email"].strip().lower()
        if Usuario.objects.filter(email__iexact=email).exists():
            raise ValidationError("Este e-mail já está cadastrado.")
        return email

    def clean(self):
        cleaned_data = super().clean()
        for field in ("username", "email", "papel"):
            if field in cleaned_data:
                setattr(self.instance, field, cleaned_data[field])

        nome = cleaned_data.get("nome", "").split()
        if nome:
            self.instance.first_name = nome[0]
            self.instance.last_name = " ".join(nome[1:])

        senha = cleaned_data.get("senha")
        confirmar_senha = cleaned_data.get("confirmar_senha")
        if senha and confirmar_senha and senha != confirmar_senha:
            self.add_error("confirmar_senha", "As senhas não coincidem.")

        if senha:
            try:
                validate_password(senha, self.instance)
            except ValidationError as error:
                self.add_error("senha", error)

        return cleaned_data

    def save(self, commit=True):
        usuario = super().save(commit=False)
        nome = self.cleaned_data["nome"].split()
        usuario.first_name = nome[0]
        usuario.last_name = " ".join(nome[1:])
        usuario.set_password(self.cleaned_data["senha"])
        usuario.matricula_institucional = gerar_matricula_institucional()

        if commit:
            usuario.save()
            self.save_m2m()
        return usuario


class BootstrapPasswordChangeForm(BootstrapFormMixin, PasswordChangeForm):
    pass
