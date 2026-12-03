
# Sistema de Gestão de Clínica Médica

## Sobre o Projeto

Este projeto foi desenvolvido como atividade acadêmica, com o objetivo de aplicar os conhecimentos adquiridos sobre desenvolvimento web utilizando Python e Django.

O sistema permite realizar o gerenciamento de uma clínica médica, facilitando o cadastro de pacientes, médicos, procedimentos, agendamentos e atendimentos.

## Tecnologias Utilizadas

- Python
- Django
- HTML
- CSS
- JavaScript
- Bootstrap
- Font Awesome
- SQLite
- Git e GitHub
- Visual Studio Code

## Funcionalidades

### Pacientes
- Cadastro de pacientes.
- Listagem de pacientes cadastrados.
- Atualização de informações.
- Exclusão de pacientes.

### Médicos
- Cadastro de médicos.
- Registro de CRM, CPF, telefone e e-mail.
- Cadastro de fotografia.
- Associação de especialidades médicas.
- Listagem, edição e exclusão de médicos.

### Procedimentos
- Cadastro de procedimentos médicos.
- Registro do custo operacional.
- Listagem, edição e exclusão de procedimentos.

### Agendas
- Agendamento de consultas.
- Seleção de paciente, médico e procedimento.
- Definição de data e horário.
- Seleção de atendimento particular ou por convênio.
- Listagem, edição e exclusão de agendamentos.

### Atendimentos
- Registro de atendimentos vinculados aos agendamentos.
- Definição da duração do atendimento.
- Identificação da sala de atendimento.
- Listagem, edição e exclusão de atendimentos.

## Regras de Negócio

O sistema possui algumas validações para auxiliar na organização dos registros:

- Impede o agendamento de consultas para o mesmo médico na mesma data e horário.
- Exige a seleção de um convênio quando o tipo de atendimento é por convênio.
- Impede, pelas telas do sistema, a exclusão de médicos, pacientes e procedimentos que possuem consultas vinculadas.
- Impede a exclusão de agendas vinculadas a atendimentos.
- Apresenta mensagens de aviso quando uma operação não é permitida.

## Estrutura do Projeto

- consultas: gerenciamento de médicos, especialidades, procedimentos, agendas e atendimentos.
- pacientes: gerenciamento dos pacientes.
- ecom: configurações principais do projeto Django.
- templates: arquivos HTML e interface do sistema.
- midias: armazenamento local das fotografias enviadas.
- manage.py: gerenciamento e execução do projeto.

## Como Executar o Projeto

### 1. Acessar a pasta do projeto

    cd atividade1-clinica-medica

### 2. Criar o ambiente virtual

    python -m venv virtual

### 3. Ativar o ambiente virtual no Windows (CMD)

    virtual\Scripts\activate

### 4. Instalar as dependências

    pip install django pillow

### 5. Executar as migrações

    python manage.py migrate

### 6. Iniciar o servidor

    python manage.py runserver

### 7. Acessar o sistema pelo navegador

    http://127.0.0.1:8000/

Em um banco de dados novo, será necessário cadastrar as especialidades médicas e os demais registros antes de utilizar todas as funcionalidades.

## Objetivo Acadêmico

O desenvolvimento deste projeto possibilitou a aplicação prática dos seguintes conceitos:

- Desenvolvimento web com Django.
- Criação de modelos e formulários.
- Operações CRUD (Create, Read, Update e Delete).
- Relacionamento entre tabelas do banco de dados.
- Criação de rotas, views e templates.
- Validação de informações.
- Desenvolvimento de interfaces com Bootstrap.
- Controle de versão com Git e GitHub.

## Considerações Finais

O sistema foi desenvolvido para fins acadêmicos, buscando aplicar os conceitos básicos de programação e desenvolvimento web na construção de uma aplicação de gerenciamento de clínica médica.

O projeto não se destina ao uso em produção ou ao armazenamento de dados reais de pacientes.
