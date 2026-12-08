from django.urls import path
from . import views
from .views import PerfilUpdateView, AlterarSenhaView

app_name = 'autenticacao'

urlpatterns = [
    path('login/', views.login_view, name='login'),
    path('cadastro/', views.cadastro_view, name='cadastro'),
    path("painel/", views.painel, name="painel"),
    path('perfil/', PerfilUpdateView.as_view(), name='perfil'),
    path('alterar-senha/', AlterarSenhaView.as_view(), name='alterar_senha'),
    path('logout/', views.logout_view, name='logout'),
]