from django.shortcuts import render, redirect
from .models import Investimento
from .forms import InvestimentoForm

def investimentos(request):
    lista_investimentos = Investimento.objects.all()
    return render(request, 'investimentos.html', {'investimentos': lista_investimentos})

def novo_investimento(request):
    if request.method == 'POST':
        form = InvestimentoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('investimentos')
    else:
        form = InvestimentoForm()
    return render(request, 'criar_investimento.html', {'form': form})

def att_investimento(request, pk):
    task = Investimento.objects.get(pk=pk)
    if request.method == 'POST':
        form = InvestimentoForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect('investimentos')
    else:
        form = InvestimentoForm(instance=task)
    return render(request, 'att_investimento.html', {'form': form})

def deletar_investimento(request, pk):
    Investimento.objects.get(pk=pk).delete()
    return redirect('investimentos')