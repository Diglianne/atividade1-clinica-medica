
from django.shortcuts import render, redirect
from pacientes.models import Paciente
from pacientes.forms import PacienteForm
from consultas.models import AgendaConsultas
from django.contrib import messages


# 1. Listar Pacientes
def listarPacientes(request):
    lista = Paciente.objects.all()
    return render(request, 'pacientes/listagem.html', {'pacientes': lista})


# 2. Criar Paciente
def adicionarPaciente(request):
    if request.method == "POST":
        form = PacienteForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('paciente_listar')
    else:
        form = PacienteForm()

    return render(request, 'pacientes/adicionar.html', {'form': form})


# 3. Editar Paciente
def editarPaciente(request, pk):
    paciente_existente = Paciente.objects.get(pk=pk)

    if request.method == "POST":
        form = PacienteForm(request.POST, instance=paciente_existente)

        if form.is_valid():
            form.save()
            return redirect('paciente_listar')
    else:
        form = PacienteForm(instance=paciente_existente)

    return render(request, 'pacientes/adicionar.html', {'form': form})


# 4. Deletar Paciente
def deletarPaciente(request, pk):
    paciente_existente = Paciente.objects.get(pk=pk)

    if request.method == "POST":

        # Verifica se existem consultas vinculadas ao paciente
        if AgendaConsultas.objects.filter(paciente=paciente_existente).exists():
            messages.warning(
                request,
                'Não é possível excluir este paciente, pois existem consultas vinculadas a ele.'
            )
            return redirect('paciente_listar')

        paciente_existente.delete()
        return redirect('paciente_listar')

    return render(request, 'paciente_deletar.html', {'paciente': paciente_existente})
