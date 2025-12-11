from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from pacientes.models import Paciente
from consultas.models import Consulta
from django.db.models import Count
from django.utils import timezone

@login_required(login_url="/auth/login/")
def inicio(request):
    # 1. Estadísticas Generales (Contadores)
    total_pacientes = Paciente.objects.count()
    total_consultas = Consulta.objects.count()
    
    # 2. Obtener los 5 últimos pacientes registrados
    ultimos_pacientes = Paciente.objects.all().order_by('-id')[:5]
    
    # 3. Obtener las 5 últimas consultas realizadas
    ultimas_consultas = Consulta.objects.all().order_by('-fecha')[:5]

    context = {
        'total_pacientes': total_pacientes,
        'total_consultas': total_consultas,
        'ultimos_pacientes': ultimos_pacientes,
        'ultimas_consultas': ultimas_consultas,
        'fecha_hoy': timezone.now()
    }
    return render(request, 'dashboard/inicio.html', context)