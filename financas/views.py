from django.shortcuts import render, redirect
from .models import Transacao
from .forms import TransacaoForm

def financas(request):
    lista_transacoes = Transacao.objects.all()
    return render(request, 'financas.html', {'transacoes': lista_transacoes})

def criar_transacao(request):
    if request.method == 'POST':
        form = TransacaoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('financas')
    else:
        form = TransacaoForm()
    return render(request, 'criar_transacao.html', {'form': form})

def att_transacao(request, pk):
    task = Transacao.objects.get(pk=pk)
    if request.method == 'POST':
        form = TransacaoForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect('financas')
    else:
        form = TransacaoForm(instance=task)
    return render(request, 'att_transacao.html', {'form': form})

def deletar_transacao(request, pk):
    Transacao.objects.get(pk=pk).delete()
    return redirect('financas')