# veiculos/admin.py

from django.contrib import admin
from .models import Veiculo, Cliente


@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ('nome', 'telefone', 'email')
    search_fields = ('nome', 'telefone', 'email')


@admin.register(Veiculo)
class VeiculoAdmin(admin.ModelAdmin):
    list_display = ('placa', 'marca', 'modelo', 'ano', 'cor', 'cliente')
    search_fields = ('placa', 'marca', 'modelo', 'cliente__nome')