from django.db import models
from django.contrib.auth.models import User

class Investimento(models.Model):
    TIPOS_RISCO = [
        ('A', 'Alto'),
        ('M', 'Médio'),
        ('B', 'Baixo'),
    ]

    TIPOS_INVESTIMENTO = [
        ('RF', 'Renda Fixa'),
        ('RV', 'Renda Variável'),
    ]

    nome = models.CharField(max_length=50)
    tipo = models.CharField(max_length=2, choices=TIPOS_INVESTIMENTO)
    risco = models.CharField(max_length=2, choices=TIPOS_RISCO)
    valor_investido = models.FloatField()
    rentabilidade = models.FloatField()
    vencimento = models.DateField()
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return f'{self.nome} {self.tipo} {self.risco} {self.valor_investido} {self.vencimento}'


