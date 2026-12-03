from django.db import models
# Importamos o Paciente lá da outra pasta para vincular as consultas a ele
from pacientes.models import Paciente 

# 1. ESPECIALIDADE
class Especialidade(models.Model):
    nome = models.CharField(max_length=150)
    imagen = models.ImageField(upload_to='fotos/especialidades', blank=True, null=True)

    def __str__(self):
        return self.nome

# 2. MEDICO
class Medico(models.Model):
    crm = models.CharField(max_length=12)
    nome = models.CharField(max_length=150)
    email = models.EmailField(max_length=200)
    telefone = models.CharField(max_length=15, blank=True)
    cpf = models.CharField(max_length=14, blank=True)
    foto = models.ImageField(upload_to='fotos/medicos', blank=True, null=True)
    especialidade = models.ForeignKey(Especialidade, on_delete=models.PROTECT, null=True, blank=True)

    def __str__(self):
        return self.nome


# 3. PROCEDIMENTO
class Procedimento(models.Model):
    nome = models.CharField(max_length=100)
    foto = models.ImageField(upload_to='fotos/procedimentos', blank=True, null=True)
    custo_operacional = models.IntegerField(default=0)

    def __str__(self):
        return self.nome

# 4. AGENDA DE CONSULTAS
class AgendaConsultas(models.Model):
    paciente = models.ForeignKey(Paciente, on_delete=models.CASCADE)
    medico = models.ForeignKey(Medico, on_delete=models.CASCADE)
    procedimento = models.ForeignKey(Procedimento, on_delete=models.PROTECT)
    data = models.DateField()
    horario = models.TimeField()

    tipo_atendimento = models.CharField(max_length=20, default='Particular')
    convenio = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return f"Consulta: {self.paciente.nome} com {self.medico.nome}"


# 5. ATENDIMENTO
class Atendimento(models.Model):
    agenda = models.ForeignKey(AgendaConsultas, on_delete=models.PROTECT)
    duracao_minutos = models.IntegerField(default=0)
    sala = models.CharField(max_length=50)

    def __str__(self):
        return self.agenda.paciente.nome

