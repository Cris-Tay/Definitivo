from django.urls import path
from . import views

urlpatterns = [
    # Ruta vacía '' significa que al entrar a /dashboard/ carga esta vista
    path('', views.inicio, name='dashboard_inicio'),
]