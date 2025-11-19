from django.contrib import admin
from .models import Investimento

@admin.register(Investimento)
class InvestimentoAdmin(admin.ModelAdmin):
    list_display = ('nome', 'tipo', 'risco', 'valor_investido', 'rentabilidade', 'vencimento')
    list_filter = ('tipo', 'risco')
    search_fields = ('nome', 'vencimento')