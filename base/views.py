from django.shortcuts import render
from django.db.models import Sum
from django.http import JsonResponse
from financas.models import Transacao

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