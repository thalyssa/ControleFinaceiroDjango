from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('chart/', views.grafico_financas, name='chart'),
    path('chartInvestimentos/', views.grafico_investimentos, name='chartInvestimentos'),
    path('sobre/', views.sobre, name='sobre'),
]