# veiculos/urls.py

from django.urls import path
from . import views

app_name = 'veiculos'

urlpatterns = [
    path('', views.listar_veiculos, name='listar'),
    path('cadastrar/', views.cadastrar_veiculo, name='cadastrar'),
    path('editar/<int:pk>/', views.editar_veiculo, name='editar'),
    path('excluir/<int:pk>/', views.excluir_veiculo, name='excluir'),
]