from django.urls import path
from . import views

urlpatterns = [
    path('financas/', views.financas, name='financas'),
    path('financas/create/', views.criar_transacao, name='nova_transacao'),
    path('financas/<int:pk>/update/', views.att_transacao, name='att_transacao'),
    path('financas/<int:pk>/delete/', views.deletar_transacao, name='deletar_transacao'),
]