# veiculos/views.py

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Veiculo
from .forms import VeiculoForm


@login_required
def listar_veiculos(request):
    veiculos = Veiculo.objects.all()
    return render(request, 'veiculos/listar.html', {'veiculos': veiculos})


@login_required
def cadastrar_veiculo(request):
    if request.method == 'POST':
        form = VeiculoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('veiculos:listar')
    else:
        form = VeiculoForm()
    return render(request, 'veiculos/form.html', {'form': form, 'titulo': 'Cadastrar Veículo'})


@login_required
def editar_veiculo(request, pk):
    veiculo = get_object_or_404(Veiculo, pk=pk)
    if request.method == 'POST':
        form = VeiculoForm(request.POST, instance=veiculo)
        if form.is_valid():
            form.save()
            return redirect('veiculos:listar')
    else:
        form = VeiculoForm(instance=veiculo)
    return render(request, 'veiculos/form.html', {'form': form, 'titulo': 'Editar Veículo'})


@login_required
def excluir_veiculo(request, pk):
    veiculo = get_object_or_404(Veiculo, pk=pk)
    if request.method == 'POST':
        veiculo.delete()
        return redirect('veiculos:listar')
    return render(request, 'veiculos/confirmar_exclusao.html', {'veiculo': veiculo})
