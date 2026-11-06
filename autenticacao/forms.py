from django import forms


class LoginForm(forms.Form):
    identificador = forms.CharField(
        label="E-mail ou usuário",
        widget=forms.TextInput(
            attrs={
                "autocomplete": "username",
                "autofocus": True,
                "class": "form-control",
            }
        ),
    )

    senha = forms.CharField(
        label="Senha",
        widget=forms.PasswordInput(
            attrs={
                "autocomplete": "current-password",
                "class": "form-control",
            }
        ),
    )