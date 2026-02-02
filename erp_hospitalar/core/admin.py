from django.contrib import admin
from .models import Paciente, Medico, Agendamento

# Register your models here.
@admin.register(Paciente)
class PacienteAdmin(admin.ModelAdmin):
    list_display = ('nome', 'cpf', 'data_nascimento', 'criado_em')
    search_fields = ('nome', 'cpf')

@admin.register(Medico)
class MedicoAdmin(admin.ModelAdmin):
    list_display = ('nome', 'crm', 'especialidade', 'ativo')
    list_filter = ('especialidade', 'ativo')

@admin.register(Agendamento)
class AgendamentoAdmin(admin.ModelAdmin):
    list_display = ('medico', 'paciente', 'data_horario', 'motivo')
    list_filter = ('medico', 'paciente')
