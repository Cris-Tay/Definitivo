from django.shortcuts import render, redirect, get_object_or_404
from .models import Paciente
from .forms import PacienteForm
from django.contrib.auth.decorators import login_required
from django.db.models import Q

@login_required(login_url="/auth/login/")
def lista_pacientes(request):
    query = request.GET.get('q')
    if query:
        # Busca por nombre O apellido (sin distinguir mayúsculas)
        pacientes = Paciente.objects.filter(
            Q(nombre__icontains=query) | Q(apellido__icontains=query)
        )
    else:
        pacientes = Paciente.objects.all().order_by('-id') # Los más nuevos primero

    return render(request, 'pacientes/lista.html', {'pacientes': pacientes})

@login_required(login_url="/auth/login/")
def crear_paciente(request):
    if request.method == 'POST':
        form = PacienteForm(request.POST)
        if form.is_valid():
            paciente = form.save()
            return redirect('detalle_paciente', paciente.id)
    else:
        form = PacienteForm()
    
    return render(request, 'pacientes/crear.html', {'form': form})

@login_required(login_url="/auth/login/")
def detalle_paciente(request, id):
    paciente = get_object_or_404(Paciente, id=id)
    # Obtenemos el historial de consultas de este paciente
    consultas = paciente.consultas.all().order_by('-fecha')
    
    context = {
        'paciente': paciente,
        'consultas': consultas
    }
    return render(request, 'pacientes/detalle.html', context)