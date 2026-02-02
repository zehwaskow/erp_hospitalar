from django.db import models

class Paciente(models.Model):
    nome = models.CharField(max_length=100)
    cpf = models.CharField(max_length=11, unique=True)
    data_nascimento = models.DateField()
    email = models.EmailField(blank=True, null=True)
    criado_em = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.nome} - {self.cpf}"

class Medico(models.Model):
    ESPECIALIDADES = [
        ('CARDIO', 'Cardiologia'),
        ('ORTHO', 'Ortopedia'),
        ('PED', 'Pediatria'),
        ('Geral', 'Clínico Geral'),
    ]

    nome = models.CharField(max_length=100)
    crm = models.CharField(max_length=20, unique=True)
    especialidade = models.CharField(max_length=10, choices=ESPECIALIDADES)
    ativo = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.nome} - {self.get_especialidade_display()}"

class Agendamento(models.Model):
    medico = models.ForeignKey(Medico, on_delete=models.CASCADE)
    paciente = models.ForeignKey(Paciente, on_delete=models.CASCADE)

    data_horario = models.TextField(blank=True, null=True)
    motivo = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"Agendamento {self.medico.nome} - {self.paciente.nome} - {self.data_horario}"
