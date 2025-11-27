from django.shortcuts import render
from django.db.models import Sum
from django.http import JsonResponse
from financas.models import Transacao
from investimentos.models import Investimento

def index(request):
    return render(request, 'index.html')

def sobre(request):
    return render(request, 'sobre.html')

# View que irá exibir o gráfico de pizza com os dados das nossas finanças divididos por categorias

def grafico_financas(request):
    categorias = []
    valores = []

    queryset = Transacao.objects.values('categoria').annotate(valor=Sum('valor')).order_by('categoria')
    for item in queryset:
        categorias.append(item['categoria'])
        valores.append(item['valor'])
    
    return JsonResponse(data={
        'labels': categorias,
        'data': valores,
    })

def grafico_investimentos(request):
    riscos = []
    valores = []

    queryset = Investimento.objects.values('risco').annotate(valor=Sum('valor_investido')).order_by('risco')
    for item in queryset:
        riscos.append(item['risco'])
        valores.append(item['valor'])
    
    return JsonResponse(data={
        'labels': riscos,
        'data': valores,
    })