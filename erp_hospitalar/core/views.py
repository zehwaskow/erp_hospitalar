from rest_framework import viewsets, filters
from django_filters.rest_framework import DjangoFilterBackend
from .models import Medico, Paciente, Agendamento
from .serializers import MedicoSerializer, PacienteSerializer, AgendamentoSerializer
import requests

class MedicoViewSet(viewsets.ModelViewSet):
    queryset = Medico.objects.all()
    serializer_class = MedicoSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ['nome', 'crm', 'especialidade']

class PacienteViewSet(viewsets.ModelViewSet):
    queryset = Paciente.objects.all()
    serializer_class = PacienteSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ['nome', 'cpf']

class AgendamentoViewSet(viewsets.ModelViewSet):
    queryset = Agendamento.objects.all().order_by('-data_horario')
    serializer_class = AgendamentoSerializer
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ['medico', 'paciente']
    ordering_fields = ['data_horario']

    def perform_create(self, serializer):
        agendamento = serializer.save()

        dados_notificacao = {
            "paciente": agendamento.paciente.nome,
            "mensagem": f"Olá! Sua consulta com {agendamento.medico.nome} foi agendada com sucesso!"
        }

        try: 
            print("📞 Django: Ligando para o Flask...")
            response = requests.post("http://microservico:5000/enviar_email", json=dados_notificacao)
            
            if response.status_code == 200:
                print("✅ Django: Flask recebeu a mensagem!")
            else:
                print(f"⚠️ Django: Flask recusou. Erro: {response.text}")
                
        except Exception as e:
            print(f"❌ Django: Flask não atendeu. O servidor de notificações está ligado? Erro: {e}")