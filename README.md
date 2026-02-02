# 🏥 ERP Hospitalar - Full Stack Python Architecture

Um sistema de gestão clínica robusto e containerizado, demonstrando uma arquitetura moderna com comunicação entre microsserviços.

## 🚀 Sobre o Projeto

Este projeto simula um ERP hospitalar focado em agendamento de consultas. O objetivo principal é demonstrar a orquestração de diferentes tecnologias do ecossistema Python em um ambiente distribuído.

**Fluxo de Funcionamento:**
1. O usuário agenda uma consulta via **Frontend (Streamlit)**.
2. O **Backend (Django)** processa a requisição, valida regras de negócio e salva no **PostgreSQL**.
3. O Backend dispara um gatilho para o **Microsserviço (Flask)**.
4. O Microsserviço processa o envio de notificação (simulação de e-mail) de forma assíncrona.

## 🛠️ Tech Stack

* **Infraestrutura:** Docker & Docker Compose
* **Backend Principal:** Django Rest Framework (DRF)
* **Banco de Dados:** PostgreSQL
* **Microsserviço:** Flask
* **Frontend:** Streamlit
* **Autenticação:** JWT (Simple JWT)
* **Gerenciamento de Deps:** Poetry

## 🏗️ Arquitetura

```mermaid
graph LR
    User["Usuário"] -- HTTP --> Front["Streamlit :8501"]
    Front -- REST API --> Back["Django API :8000"]
    Back -- SQL --> DB[("Postgres :5432")]
    Back -- HTTP/Trigger --> Micro["Flask Notificações :5000"]
```


⚙️ Como Rodar o Projeto
Pré-requisitos
Docker e Docker Compose instalados.

Passo a Passo
Clone o repositório:

Bash
git clone [https://github.com/SEU_USUARIO/erp_hospitalar.git](https://github.com/SEU_USUARIO/erp_hospitalar.git)
cd erp_hospitalar
Suba os containers:

Bash
docker-compose up --build
Crie um Superusuário (Apenas na primeira vez): Abra um novo terminal e execute:

Bash
docker-compose exec backend python manage.py createsuperuser
Siga as instruções para criar login e senha.

Acesse o Sistema:

Dashboard: http://localhost:8501

API Documentation (Swagger): http://localhost:8000/api/docs/

🧪 Testando o Fluxo
Acesse o Dashboard (localhost:8501).

Faça login com o usuário criado no passo 3.

No menu lateral, vá em "Novo Agendamento".

Insira os IDs (Ex: Médico 1, Paciente 1) e os dados da consulta.

Ao salvar, verifique o terminal onde o Docker está rodando. Você verá o log do Flask:

📧 ENVIANDO EMAIL SIMULADO...

📝 Endpoints da API
POST /api/token/ - Obtém o Token JWT.

GET/POST /api/medicos/ - Gestão de Médicos.

GET/POST /api/pacientes/ - Gestão de Pacientes.

GET/POST /api/agendamentos/ - Criação de consultas (Dispara gatilho para o Flask).
