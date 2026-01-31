# 🗂️ Gerenciador de Tarefas com Flask

Aplicação web desenvolvida em **Python com Flask**, focada em **gerenciamento individual de tarefas**, com **sistema de autenticação (login e cadastro)** e persistência de dados.

Cada usuário possui uma conta própria e acesso exclusivo às suas tarefas, garantindo isolamento de dados e controle de sessão. O projeto foi construído seguindo boas práticas iniciais de organização backend, uso de ORM e autenticação.

Este repositório faz parte do meu **portfólio de estudos em desenvolvimento backend**, com foco em aplicações web, APIs e lógica de negócio.

---

## 🚀 Funcionalidades

* Cadastro de usuários
* Autenticação (login e logout)
* Controle de sessão com Flask-Login
* Criação e listagem de tarefas por usuário
* Associação de tarefas ao usuário autenticado
* Interface web utilizando templates HTML
* Persistência de dados com SQLite

---

## 🛠️ Stack Tecnológica

* **Python 3**
* **Flask** — framework web
* **Flask-Login** — autenticação e gerenciamento de sessão
* **Flask-SQLAlchemy** — ORM
* **SQLite** — banco de dados relacional
* **HTML5 / CSS3** — camada de apresentação | front-end

---

## 📁 Estrutura do Projeto

```
flask/
│── app.py            # Arquivo principal da aplicação
│── models.py         # Modelos e configuração do banco de dados
│── routes.py         # Rotas e regras de negócio
│── requirements.txt  # Dependências do projeto
│── README.md
│
├── instance/
│   └── database.db   # Banco de dados SQLite
│
├── templates/        # Templates HTML
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   └── edit.html
│
├── static/           # Arquivos estáticos
│   └── style.css
│
└── venv/             # Ambiente virtual
```

---

## ⚙️ Como Executar Localmente

### 1. Criar e ativar o ambiente virtual

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux / macOS
source venv/bin/activate
```

### 2. Instalar as dependências

```bash
pip install -r requirements.txt
```

### 3. Executar a aplicação

```bash
python app.py
```

A aplicação estará disponível em:

```
http://127.0.0.1:5000
```

---

## 🔐 Autenticação e Segurança

A autenticação é realizada com **Flask-Login**, garantindo:

* Controle de sessão por usuário
* Proteção de rotas autenticadas
* Associação correta entre usuários e tarefas

Usuários não autenticados são automaticamente redirecionados para a página de login.

---

## 🎯 Objetivos de Aprendizado

Com este projeto, foram trabalhados os seguintes conceitos:

* Desenvolvimento backend com Flask
* Organização de um projeto web em camadas
* Autenticação e autorização de usuários
* Uso de ORM para comunicação com banco de dados
* Estruturação de aplicações web escaláveis

---

## 🔮 Possíveis Melhorias Futuras

* Edição e exclusão de tarefas
* Marcação de tarefas como concluídas
* Implementação de hash de senha mais robusto
* Paginação e filtros de tarefas
* Criação de API REST
* Deploy em ambiente de produção

---

## 👨‍💻 Autor

**Matheus Pessoa Telles de Oliveira**
Estudante de ADS - 4 período

---

📌 Projeto desenvolvido para fins educacionais e de portfólio.
