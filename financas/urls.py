from django.urls import path
from . import views

urlpatterns = [
    path('financas/', views.financas, name='financas')
]