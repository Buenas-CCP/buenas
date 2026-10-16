from django.urls import path
from . import views

app_name = 'core'


urlpatterns = [
    path("", views.home, name='home' ),
    path('login/', views.login_view, name='login'),
    path('cadastro/', views.cadastro_view, name='cadastro'),
    path("painel/", views.painel, name="painel"),
]
 