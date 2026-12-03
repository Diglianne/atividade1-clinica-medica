
from django.shortcuts import render, redirect
from .models import Medico, Especialidade, Procedimento, AgendaConsultas, Atendimento
from pacientes.models import Paciente
from django.contrib import messages


# ==================== PÁGINA INICIAL ====================

def dashboard(request):
    return render(request, 'dashboard.html')


# ==================== MÉDICOS ====================

def listarMedicos(request):
    medicos = Medico.objects.all()
    return render(request, 'medico_listar.html', {'medicos': medicos})


def criarMedico(request):
    if request.method == "POST":
        crm = request.POST.get('crm')
        nome = request.POST.get('nome')
        email = request.POST.get('email')
        telefone = request.POST.get('telefone', '')
        cpf = request.POST.get('cpf', '')
        foto = request.FILES.get('foto')
        especialidade_id = request.POST.get('especialidade') or None

        novo = Medico(
            crm=crm,
            nome=nome,
            email=email,
            telefone=telefone,
            cpf=cpf,
            foto=foto,
            especialidade_id=especialidade_id
        )

        novo.save()
        return redirect('medico_listar')

    especialidades = Especialidade.objects.all().order_by('nome')

    return render(request, 'medico_criar.html', {
        'especialidades': especialidades
    })


def atualizarMedico(request, pk):
    medico = Medico.objects.get(id=pk)

    if request.method == "POST":
        medico.crm = request.POST.get('crm')
        medico.nome = request.POST.get('nome')
        medico.email = request.POST.get('email')
        medico.telefone = request.POST.get('telefone', '')
        medico.cpf = request.POST.get('cpf', '')
        medico.especialidade_id = request.POST.get('especialidade') or None

        if request.FILES.get('foto'):
            medico.foto = request.FILES.get('foto')

        medico.save()
        return redirect('medico_listar')

    contexto = {
        'medico': medico,
        'especialidades': Especialidade.objects.all().order_by('nome')
    }

    return render(request, 'medico_atualizar.html', contexto)


def deletarMedico(request, pk):
    medico = Medico.objects.get(id=pk)

    if request.method == "POST":

        # Verifica se existem consultas vinculadas ao médico
        if AgendaConsultas.objects.filter(medico=medico).exists():
            messages.warning(
                request,
                'Não é possível excluir este médico, pois existem consultas vinculadas a ele.'
            )
            return redirect('medico_listar')

        medico.delete()
        return redirect('medico_listar')

    return render(request, 'medico_deletar.html', {'medico': medico})


# ==================== AGENDAS (CONSULTAS) ====================

def listarAgendas(request):
    agendas = AgendaConsultas.objects.all()
    return render(request, 'agenda_listar.html', {'agendas': agendas})


def criarAgenda(request):
    if request.method == "POST":
        paciente_id = request.POST.get('paciente')
        medico_id = request.POST.get('medico')
        procedimento_id = request.POST.get('procedimento')
        data = request.POST.get('data')
        horario = request.POST.get('horario')
        tipo_atendimento = request.POST.get('tipo_atendimento', 'Particular')
        convenio = request.POST.get('convenio', '')

        # Validação do convênio
        if tipo_atendimento == 'Particular':
            convenio = ''

        elif tipo_atendimento == 'Convênio' and not convenio:
            messages.warning(request, 'Selecione um convênio.')
            return redirect('agenda_criar')

        # Verifica se o médico já possui consulta no mesmo horário
        if AgendaConsultas.objects.filter(
            medico_id=medico_id,
            data=data,
            horario=horario
        ).exists():
            messages.warning(
                request,
                'Este médico já possui uma consulta agendada nesta data e horário.'
            )
            return redirect('agenda_criar')

        AgendaConsultas.objects.create(
            paciente_id=paciente_id,
            medico_id=medico_id,
            procedimento_id=procedimento_id,
            data=data,
            horario=horario,
            tipo_atendimento=tipo_atendimento,
            convenio=convenio
        )

        return redirect('agenda_listar')

    contexto = {
        'pacientes': Paciente.objects.all(),
        'medicos': Medico.objects.all(),
        'procedimentos': Procedimento.objects.all()
    }

    return render(request, 'agenda_criar.html', contexto)


def atualizarAgenda(request, pk):
    agenda = AgendaConsultas.objects.get(id=pk)

    if request.method == "POST":
        agenda.paciente_id = request.POST.get('paciente')
        agenda.medico_id = request.POST.get('medico')
        agenda.procedimento_id = request.POST.get('procedimento')
        agenda.data = request.POST.get('data')
        agenda.horario = request.POST.get('horario')
        agenda.tipo_atendimento = request.POST.get('tipo_atendimento', agenda.tipo_atendimento)
        agenda.convenio = request.POST.get('convenio', '')

        # Validação do convênio
        if agenda.tipo_atendimento == 'Particular':
            agenda.convenio = ''

        elif agenda.tipo_atendimento == 'Convênio' and not agenda.convenio:
            messages.warning(request, 'Selecione um convênio.')
            return redirect('agenda_atualizar', pk=pk)

        # Verifica se existe outra consulta no mesmo horário
        if AgendaConsultas.objects.filter(
            medico_id=agenda.medico_id,
            data=agenda.data,
            horario=agenda.horario
        ).exclude(id=pk).exists():
            messages.warning(
                request,
                'Este médico já possui uma consulta agendada nesta data e horário.'
            )
            return redirect('agenda_atualizar', pk=pk)

        agenda.save()
        return redirect('agenda_listar')

    contexto = {
        'agenda': agenda,
        'pacientes': Paciente.objects.all(),
        'medicos': Medico.objects.all(),
        'procedimentos': Procedimento.objects.all()
    }

    return render(request, 'agenda_atualizar.html', contexto)


def deletarAgenda(request, pk):
    agenda = AgendaConsultas.objects.get(id=pk)

    if request.method == "POST":

        # Verifica se existe atendimento vinculado à agenda
        if Atendimento.objects.filter(agenda=agenda).exists():
            messages.warning(
                request,
                'Não é possível excluir esta agenda, pois existe um atendimento vinculado.'
            )
            return redirect('agenda_listar')

        agenda.delete()
        return redirect('agenda_listar')

    return render(request, 'agenda_deletar.html', {'agenda': agenda})


# ==================== PROCEDIMENTOS ====================

def listarProcedimentos(request):
    procedimentos = Procedimento.objects.all()
    return render(request, 'procedimento_listar.html', {'procedimentos': procedimentos})


def criarProcedimento(request):
    if request.method == "POST":
        nome = request.POST.get('nome')
        custo = request.POST.get('custo_operacional')

        novo = Procedimento(
            nome=nome,
            custo_operacional=custo
        )

        novo.save()
        return redirect('procedimento_listar')

    return render(request, 'procedimento_criar.html')


def atualizarProcedimento(request, pk):
    procedimento = Procedimento.objects.get(id=pk)

    if request.method == "POST":
        procedimento.nome = request.POST.get('nome')
        procedimento.custo_operacional = request.POST.get('custo_operacional')

        procedimento.save()
        return redirect('procedimento_listar')

    return render(request, 'procedimento_atualizar.html', {'procedimento': procedimento})


def deletarProcedimento(request, pk):
    procedimento = Procedimento.objects.get(id=pk)

    if request.method == "POST":

        # Verifica se existem consultas vinculadas ao procedimento
        if AgendaConsultas.objects.filter(procedimento=procedimento).exists():
            messages.warning(
                request,
                'Não é possível excluir este procedimento, pois existem consultas vinculadas a ele.'
            )
            return redirect('procedimento_listar')

        procedimento.delete()
        return redirect('procedimento_listar')

    return render(request, 'procedimento_deletar.html', {'procedimento': procedimento})


# ==================== ATENDIMENTOS ====================

def listarAtendimentos(request):
    atendimentos = Atendimento.objects.all()
    return render(request, 'atendimento_listar.html', {'atendimentos': atendimentos})


def criarAtendimento(request):
    if request.method == "POST":
        agenda_id = request.POST.get('agenda')
        duracao_minutos = request.POST.get('duracao_minutos')
        sala = request.POST.get('sala')

        novo = Atendimento(
            agenda_id=agenda_id,
            duracao_minutos=duracao_minutos,
            sala=sala
        )

        novo.save()
        return redirect('atendimento_listar')

    agendas = AgendaConsultas.objects.all()

    return render(request, 'atendimento_criar.html', {'agendas': agendas})


def atualizarAtendimento(request, pk):
    atendimento = Atendimento.objects.get(id=pk)

    if request.method == "POST":
        atendimento.agenda_id = request.POST.get('agenda')
        atendimento.duracao_minutos = request.POST.get('duracao_minutos')
        atendimento.sala = request.POST.get('sala')

        atendimento.save()
        return redirect('atendimento_listar')

    contexto = {
        'atendimento': atendimento,
        'agendas': AgendaConsultas.objects.all()
    }

    return render(request, 'atendimento_atualizar.html', contexto)


def deletarAtendimento(request, pk):
    atendimento = Atendimento.objects.get(id=pk)

    if request.method == "POST":
        atendimento.delete()
        return redirect('atendimento_listar')

    return render(request, 'atendimento_deletar.html', {'atendimento': atendimento})
