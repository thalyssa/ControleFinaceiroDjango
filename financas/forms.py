# Importação da classe de formulários do Django e do nosso modelo de entidade definido no arquivo models.py

from django import forms
from .models import Transacao

class TransacaoForm(forms.ModelForm):
    class Meta:
        model = Transacao
        fields = ['descricao','tipo', 'valor', 'categoria', 'data', 'usuario']