from django.urls import path
from . import views

urlpatterns = [
    path('investimentos/', views.investimentos, name='investimentos')
]