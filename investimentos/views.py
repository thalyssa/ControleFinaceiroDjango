from django.shortcuts import render
from .models import Investimento

def investimentos(request):
    lista_investimentos = Investimento.objects.all()
    return render(request, 'investimentos.html', {'investimentos': lista_investimentos})