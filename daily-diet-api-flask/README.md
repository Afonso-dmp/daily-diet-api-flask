# Daily Diet API - Flask

API RESTful para controle de dieta diária, desenvolvida com Flask, SQLAlchemy, Flask-Login e Bcrypt.

## Funcionalidades

- Cadastro de usuário
- Login e logout
- CRUD completo de refeições
- Marcar refeição como dentro ou fora da dieta
- Listar refeições do usuário autenticado
- Buscar refeição por ID
- Métricas da dieta:
  - total de refeições
  - total dentro da dieta
  - total fora da dieta
  - melhor sequência de refeições dentro da dieta

## Tecnologias

- Python
- Flask
- Flask-SQLAlchemy
- Flask-Login
- Flask-Bcrypt
- SQLite

## Como rodar o projeto

### 1. Criar ambiente virtual

```bash
python -m venv venv
```

### 2. Ativar ambiente virtual

Windows:

```bash
venv\Scripts\activate
```

Linux/Mac:

```bash
source venv/bin/activate
```

### 3. Instalar dependências

```bash
pip install -r requirements.txt
```

### 4. Rodar a aplicação

```bash
python run.py
```

A API será executada em:

```text
http://localhost:5000
```

## Rotas

### Usuários

#### Criar usuário

```http
POST /users
```

Body:

```json
{
  "name": "Gabriel",
  "email": "gabriel@email.com",
  "password": "123456"
}
```

#### Login

```http
POST /login
```

Body:

```json
{
  "email": "gabriel@email.com",
  "password": "123456"
}
```

#### Logout

```http
POST /logout
```

---

### Refeições

#### Criar refeição

```http
POST /meals
```

Body:

```json
{
  "name": "Almoço",
  "description": "Frango grelhado com salada",
  "date_time": "2026-04-26 12:30:00",
  "is_on_diet": true
}
```

#### Listar refeições

```http
GET /meals
```

#### Buscar refeição por ID

```http
GET /meals/1
```

#### Atualizar refeição

```http
PUT /meals/1
```

Body:

```json
{
  "name": "Jantar",
  "description": "Omelete com legumes",
  "date_time": "2026-04-26 19:30:00",
  "is_on_diet": true
}
```

#### Deletar refeição

```http
DELETE /meals/1
```

#### Métricas

```http
GET /meals/metrics
```

## Observação

As rotas de refeições exigem usuário autenticado.
