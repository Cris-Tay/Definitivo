from django.shortcuts import render, redirect, get_object_or_404
from pacientes.models import Paciente
from .models import Consulta, ImagenDermatologica
from django.contrib.auth.decorators import login_required

@login_required(login_url="/auth/login/")
def crear_consulta(request, paciente_id):
    paciente = get_object_or_404(Paciente, id=paciente_id)

    if request.method == "POST":
        consulta = Consulta.objects.create(
            paciente=paciente,
            motivo=request.POST["motivo"],
            diagnostico=request.POST.get("diagnostico"),
            tratamiento=request.POST.get("tratamiento")
        )
        return redirect("detalle_consulta", consulta.id)

    return render(request, "consultas/crear.html", {"paciente": paciente})

@login_required(login_url="/auth/login/")
def detalle_consulta(request, id):
    consulta = get_object_or_404(Consulta, id=id)
    return render(request, "consultas/detalle.html", {"consulta": consulta})

@login_required(login_url="/auth/login/")
def agregar_imagen(request, consulta_id):
    consulta = get_object_or_404(Consulta, id=consulta_id)

    if request.method == "POST":
        ImagenDermatologica.objects.create(
            consulta=consulta,
            imagen=request.FILES["imagen"],
            descripcion=request.POST.get("descripcion")
        )
        return redirect("detalle_consulta", consulta.id)

    return render(request, "consultas/agregar_imagen.html", {"consulta": consulta})
