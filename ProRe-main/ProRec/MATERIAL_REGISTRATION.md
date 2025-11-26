# 📋 Guia: Cadastro de Resíduos - Frontend e Backend

## Visão Geral

Este documento descreve como o sistema **ProRec** implementa o fluxo completo de cadastro de resíduos (materiais) com comunicação entre frontend e backend.

## Arquitetura

```
┌─────────────────────────────────────────────────────────────────┐
│                      FRONTEND (Dashboard)                       │
│  - Formulário HTML com validação de dados                       │
│  - Alpine.js para interatividade                                │
│  - Envio de dados via Fetch API                                 │
└────────────────────────────┬────────────────────────────────────┘
                             │ HTTP POST
                             │ JSON
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│              BACKEND (Flask REST API)                           │
│  - Validação robusta dos dados                                  │
│  - Autenticação e autorização                                   │
│  - Persistência no banco de dados                               │
└────────────────────────────┬────────────────────────────────────┘
                             │ HTTP Response
                             │ JSON
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                   BANCO DE DADOS                                │
│  - Tabela: materials                                            │
│  - Status: pending (aguardando aprovação)                       │
└─────────────────────────────────────────────────────────────────┘
```

## Fluxo Passo a Passo

### 1. **Usuário Acessa o Dashboard**

```
GET /produtor/
↓
Renderiza: templates/producer/dashboard.html
↓
Alpine.js carrega dados da API:
  - /api/producer/stats
  - /api/producer/achievements
  - /api/producer/collections
  - /api/producer/materials (RESÍDUOS CADASTRADOS)
  - /api/producer/collection-points
  - /api/producer/events/today
```

### 2. **Usuário Preenche o Formulário**

O formulário "Publicar Novo Resíduo" contém:

```html
<form @submit.prevent="submitMaterial">
  ├─ Nome do Resíduo (obrigatório)
  ├─ Categoria (obrigatório)
  │  ├─ Plástico
  │  ├─ Vidro
  │  ├─ Papel
  │  ├─ Metal
  │  ├─ Eletrônicos
  │  └─ Orgânico
  ├─ Descrição (obrigatório)
  ├─ Localização (obrigatório)
  └─ Quantidade (opcional)
     └─ Ex: "50kg", "100 unidades"
```

**Validação Frontend:**
- Campo obrigatório está preenchido?
- Categoria está selecionada?
- Descrição não está vazia?

### 3. **Frontend Envia Dados para Backend**

**Método:** POST
**Endpoint:** `/api/producer/materials`
**Headers:**
- `Content-Type: application/json`
- `X-CSRFToken: (token de segurança)`

**Payload JSON:**
```json
{
  "name": "Garrafas de Plástico PET",
  "category": "plastico",
  "description": "Garrafas plásticas vazias prontas para reciclagem",
  "location": "Rua Principal, 123 - São Paulo",
  "quantity": "50kg"
}
```

### 4. **Backend Processa a Requisição**

**Arquivo:** `routes/api.py` → `producer_create_material()`

#### 4.1 Autenticação
```python
@login_required              # Usuário deve estar autenticado
@active_user_required        # Usuário deve estar ativo
@producer_required           # Usuário deve ter tipo PRODUTOR
```

#### 4.2 Validação
```python
# Verifica se dados foram enviados
if not data:
    return 400 - "Nenhum dado foi enviado"

# Valida campos obrigatórios
if not name:    return 400 - "Nome do resíduo é obrigatório"
if not category:    return 400 - "Categoria é obrigatório"
if not description: return 400 - "Descrição é obrigatório"
if not location:    return 400 - "Localização é obrigatório"

# Valida categoria (deve estar em CategoriaMaterial enum)
valid_categories = ['plastico', 'vidro', 'papel', 'metal', 'eletronicos', 'organico']
if category not in valid_categories:
    return 400 - "Categoria inválida"

# Valida comprimento mínimo
if len(name) < 3:
    return 400 - "Nome deve ter pelo menos 3 caracteres"

if len(description) < 10:
    return 400 - "Descrição deve ter pelo menos 10 caracteres"
```

#### 4.3 Criação do Objeto Material
```python
material = Material(
    nome=name,
    categoria=category,
    descricao=description,
    localizacao=location,
    quantidade=quantity or None,
    produtor_id=current_user.id,
    status=StatusMaterial.PENDING.value  # Padrão: 'pending'
)
```

#### 4.4 Salvamento no Banco
```python
db.session.add(material)
db.session.commit()
```

### 5. **Backend Retorna Resposta**

**Status:** 201 (Created)

**Response JSON:**
```json
{
  "success": true,
  "message": "Resíduo cadastrado com sucesso! Aguarde aprovação da curadoria.",
  "material": {
    "id": 1,
    "name": "Garrafas de Plástico PET",
    "category": "Plástico",
    "category_value": "plastico",
    "description": "Garrafas plásticas vazias...",
    "location": "Rua Principal, 123",
    "quantity": "50kg",
    "status": "pending",
    "status_display": "Aguardando",
    "feedback": null,
    "points": 0,
    "producer": "Produtor Teste",
    "producer_id": 1,
    "curator_id": null,
    "date": "25/11/2024",
    "reviewed_date": null
  }
}
```

### 6. **Frontend Atualiza a Interface**

```javascript
// Se sucesso (201)
✓ Limpa o formulário
✓ Adiciona novo material à lista
✓ Mostra mensagem de sucesso
✓ Fecha o formulário
✓ Recarrega a lista de materiais

// Se erro (400, 500)
✗ Exibe mensagem de erro específica
✗ Mantém o formulário aberto para correção
```

### 7. **Material Aparece no Dashboard**

Na aba "O que posso fazer", seção "Materiais Publicados":

```
┌─────────────────────────────────────────┐
│ Garrafas de Plástico PET                │
│ [Plástico] [Aguardando curadoria]       │
│ Descrição: Garrafas plásticas vazias... │
│ Localização: Rua Principal, 123         │
│ Data: 25/11/2024                        │
│ Feedback: (será preenchido se reprovado)│
└─────────────────────────────────────────┘
```

Status pode ser:
- 🟡 **Aguardando** - Esperando revisão do curador
- 🟢 **Aprovado** - Material foi aceito, pontos concedidos
- 🔴 **Reprovado** - Material foi rejeitado

## Estrutura do Banco de Dados

### Tabela: `materials`

| Campo | Tipo | Descrição |
|-------|------|-----------|
| `id` | Integer | Chave primária |
| `nome` | String(200) | Nome do resíduo |
| `categoria` | String(50) | Categoria (plastico, vidro, etc) |
| `descricao` | Text | Descrição detalhada |
| `localizacao` | String(300) | Endereço/local do resíduo |
| `quantidade` | String(100) | Quantidade (ex: "50kg") |
| `status` | String(20) | pending, approved, rejected |
| `feedback` | Text | Feedback do curador (se houver) |
| `pontos_concedidos` | Integer | Pontos award para produtor |
| `produtor_id` | Integer | FK para users (quem cadastrou) |
| `curador_id` | Integer | FK para users (quem revisou) |
| `criado_em` | DateTime | Data/hora de criação |
| `revisado_em` | DateTime | Data/hora da revisão |

## Estados do Material

```
┌─────────────┐
│   CRIADO    │ Status: pending
│             │ Curador: NULL
│  (cadastro) │ Pontos: 0
└──────┬──────┘
       │
       ├─ APROVADO ────────┐
       │  status: approved  │
       │  curador: id       │
       │  pontos: +50 (padrão)
       │
       └─ REPROVADO ──────┐
          status: rejected │
          curador: id      │
          feedback: texto  │
          pontos: 0
```

## Validação de Dados

### Frontend (Formulário)
- Campo obrigatório está preenchido?
- Tipo de dado correto?

### Backend (API)
- Dados foram enviados?
- Todos os campos obrigatórios estão presentes?
- Categoria é válida?
- Comprimento mínimo atendido?
- Usuário está autenticado e autorizado?
- Formato de dados é válido?

## Endpoints Relacionados

### Produtor
| Método | Endpoint | Descrição |
|--------|----------|-----------|
| GET | `/api/producer/materials` | Lista materiais do produtor |
| POST | `/api/producer/materials` | Criar novo material |
| GET | `/api/producer/stats` | Estatísticas (pontos, coletas) |

### Curador
| Método | Endpoint | Descrição |
|--------|----------|-----------|
| GET | `/api/curator/pending-materials` | Materiais aguardando revisão |
| POST | `/api/curator/materials/<id>/approve` | Aprovar material |
| POST | `/api/curator/materials/<id>/reject` | Rejeitar material |

## Tratamento de Erros

### Erro 400 - Bad Request
```
Possíveis motivos:
- Campo obrigatório faltando
- Categoria inválida
- Dados malformados
- Comprimento mínimo não atingido

Resposta:
{
  "error": "Descrição específica do erro"
}
```

### Erro 401 - Unauthorized
```
Possível motivo:
- Usuário não está autenticado

Resposta:
Redireciona para página de login
```

### Erro 403 - Forbidden
```
Possíveis motivos:
- Usuário não é produtor
- Usuário não está ativo

Resposta:
Acesso negado
```

### Erro 500 - Internal Server Error
```
Possível motivo:
- Erro ao salvar no banco de dados
- Erro no processamento

Resposta:
{
  "error": "Erro ao cadastrar resíduo: ..."
}
```

## Testando o Fluxo

### 1. Executar o script de teste
```bash
python test_material_flow.py
```

Este script:
- ✓ Cria um usuário produtor de teste
- ✓ Cria um material de teste
- ✓ Testa o endpoint GET /api/producer/materials
- ✓ Testa o endpoint POST /api/producer/materials
- ✓ Verifica se os dados foram salvos no banco

### 2. Teste Manual via Browser
1. Abra http://localhost:5000
2. Faça login como produtor
3. Acesse a aba "O que posso fazer"
4. Clique em "Adicionar Novo Material"
5. Preencha o formulário
6. Clique em "Publicar"
7. Verifique se aparece na lista "Materiais Publicados"

### 3. Teste via cURL
```bash
curl -X POST http://localhost:5000/api/producer/materials \
  -H "Content-Type: application/json" \
  -H "X-CSRFToken: seu_token_aqui" \
  -d '{
    "name": "Garrafas de Plástico",
    "category": "plastico",
    "description": "Garrafas plásticas vazias prontas para reciclagem",
    "location": "São Paulo, SP",
    "quantity": "50kg"
  }'
```

## Melhorias Futuras

- [ ] Upload de fotos do resíduo
- [ ] Localização via GPS
- [ ] Agendamento de coleta
- [ ] Histórico de preço de reciclagem
- [ ] Notificação quando material é aprovado/rejeitado
- [ ] API pública para integração com plataformas externas

## Arquivos Principais

```
ProRec/
├── routes/
│   └── api.py                    # Endpoint /api/producer/materials
├── models/
│   └── material.py               # Classe Material
├── templates/
│   └── producer/
│       └── dashboard.html        # Formulário frontend
├── test_material_flow.py         # Script de teste
└── MATERIAL_REGISTRATION.md      # Este arquivo
```

## Fluxograma Completo

```
Usuário Produtor
       │
       │ Acessa /produtor/
       ▼
   Dashboard carrega
   (Alpine.js)
       │
       │ Clica "Adicionar Novo Material"
       ▼
   Formulário abre
       │
       │ Preenche dados
       ▼
   Clica "Publicar"
       │
       │ submitMaterial() - Validação frontend
       │
       ├─ Erro? → Mostra alerta
       │
       │ Envia POST /api/producer/materials
       ▼
   BACKEND - producer_create_material()
       │
       │ Autenticação: @login_required
       │ Autorização: @producer_required
       │ Validação: Todos os campos
       │
       ├─ Erro na validação?
       │  └─ Retorna 400 com mensagem
       │
       │ Cria objeto Material
       │ Salva no banco de dados
       │
       ▼
   Retorna 201 com dados do material
       │
       │ Frontend recebe
       ▼
   Limpa formulário
   Adiciona à lista
   Mostra mensagem de sucesso
       │
       │ Material aparece na lista com status
       │ "Aguardando curadoria"
       ▼
   Curador revisa (em outro fluxo)
       │
       ├─ Aprova? → Status "Aprovado" + Pontos
       └─ Reprova? → Status "Reprovado" + Feedback
```

---

**Criado em:** 25 de novembro de 2024
**Versão:** 1.0
**Autenticação:** Flask-Login
**Banco de Dados:** SQLAlchemy (SQLite/PostgreSQL)
