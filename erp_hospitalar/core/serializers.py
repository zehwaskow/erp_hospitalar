from rest_framework import serializers
from .models import Medico, Paciente
from .models import Agendamento

class MedicoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Medico
        fields = '__all__'

class PacienteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Paciente
        fields = '__all__'

class AgendamentoSerializer(serializers.ModelSerializer):
    medico_nome = serializers.StringRelatedField(source='medico', read_only=True)
    paciente_nome = serializers.StringRelatedField(source='paciente', read_only=True)

    class Meta:
        model = Agendamento
        fields = ['id', 'medico', 'medico_nome', 'paciente', 'paciente_nome', 'data_horario', 'motivo']
