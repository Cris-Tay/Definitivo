from django.urls import path
from . import views

urlpatterns = [
    path('crear/<uuid:paciente_id>/', views.crear_consulta, name='crear_consulta'),
    path('detalle/<uuid:id>/', views.detalle_consulta, name='detalle_consulta'),
    path('imagen/<uuid:consulta_id>/', views.agregar_imagen, name='agregar_imagen'),
]
