# Importação da classe de formulários do Django e do nosso modelo de entidade definido no arquivo models.py

from django import forms
from .models import Investimento

class InvestimentoForm(forms.ModelForm):
    class Meta:
        model = Investimento
        fields = ['nome', 'tipo', 'risco', 'valor_investido', 'rentabilidade', 'vencimento', 'usuario']