from django.shortcuts import render
from .models import Transacao

def financas(request):
    lista_transacoes = Transacao.objects.all()
    return render(request, 'financas.html', {'transacoes': lista_transacoes})
