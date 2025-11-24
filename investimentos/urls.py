from django.urls import path
from . import views

urlpatterns = [
    path('investimentos/', views.investimentos, name='investimentos'),
    path('investimentos/create/', views.novo_investimento, name='novo_investimento'),
    path('investimentos/<int:pk>/update/', views.att_investimento, name='att_investimento'),
    path('investimentos/<int:pk>/delete/', views.deletar_investimento, name='deletar_investimento'),
]