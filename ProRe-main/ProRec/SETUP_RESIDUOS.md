# 🚀 Cadastro de Resíduos - Guia Rápido

## O que foi implementado?

✅ **Comunicação Frontend ↔ Backend** para cadastro de resíduos
✅ **Validação robusta** de dados na API
✅ **Formulário interativo** com Alpine.js
✅ **Banco de dados** persistente com SQLAlchemy
✅ **Tratamento de erros** completo
✅ **Script de teste** para verificação

## Como usar?

### 1️⃣ Iniciar a aplicação

```bash
cd c:\Users\beltr\OneDrive\Desktop\ProRe-main\ProRec
python app.py
```

Acesse: http://localhost:5000

### 2️⃣ Fazer login como Produtor

```
Email: seu_email@exemplo.com
Senha: sua_senha
```

> Nota: O usuário deve ter tipo "Produtor" e status "Ativo"

### 3️⃣ Acessar o Dashboard

1. Clique em "Dashboard do Produtor"
2. Abra a aba **"O que posso fazer"**
3. Clique no botão **"Adicionar Novo Material"**

### 4️⃣ Preencher o Formulário

| Campo | Obrigatório | Exemplo |
|-------|-------------|---------|
| Nome do Resíduo | ✅ Sim | Garrafas de Plástico PET |
| Categoria | ✅ Sim | Plástico |
| Descrição | ✅ Sim | Garrafas vazias prontas para reciclagem |
| Localização | ✅ Sim | Rua Principal, 123 - São Paulo |
| Quantidade | ❌ Não | 50kg |

### 5️⃣ Publicar

Clique em **"Publicar"** e aguarde a confirmação.

Material aparecerá na seção **"Materiais Publicados"** com status **"Aguardando curadoria"**.

## 📊 Fluxo de Dados

```
Frontend (Dashboard)
    ↓ (FormData JSON)
Backend (API /api/producer/materials)
    ↓ (Validação)
Banco de Dados (Tabela materials)
    ↓ (Resposta JSON)
Frontend (Atualiza lista)
```

## 🧪 Testar

### Executar teste automático

```bash
python test_material_flow.py
```

### Testar com cURL

```bash
curl -X POST http://localhost:5000/api/producer/materials \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Vidro Reciclável",
    "category": "vidro",
    "description": "Garrafas e frascos de vidro transparente",
    "location": "São Paulo, SP",
    "quantity": "100 unidades"
  }'
```

## 📁 Arquivos Modificados

### Backend
- **`routes/api.py`** - Endpoint melhorado com validação robusta
  - POST `/api/producer/materials` - Criar material
  - GET `/api/producer/materials` - Listar materiais

### Frontend
- **`templates/producer/dashboard.html`** - Formulário com campo de quantidade
  - Validação de dados no cliente
  - Integração com API
  - Feedback visual (sucesso/erro)

### Testes & Documentação
- **`test_material_flow.py`** - Script de teste do fluxo completo
- **`MATERIAL_REGISTRATION.md`** - Documentação técnica completa

## ✨ Funcionalidades

### ✅ Implementadas
- Cadastro de resíduos (materiais)
- Validação de todos os campos
- Persistência no banco de dados
- Listagem de materiais cadastrados
- Status de cada material (Aguardando, Aprovado, Reprovado)
- Mensagens de erro específicas
- Autenticação e autorização

### 🔄 Relacionadas (já existentes)
- Revisão de materiais por curadores
- Aprovação/rejeição com feedback
- Concessão de pontos (gamificação)
- Histórico de coletas
- Sistema de conquistas

## 🔍 Verificar o Banco de Dados

```bash
python view_db.py
```

Ou acessar diretamente:

```bash
python -c "from app import app; from models import Material; 
with app.app_context(): 
    materials = Material.query.all()
    for m in materials: 
        print(f'{m.nome} - {m.status}')"
```

## 📋 Estrutura de Resposta da API

### Sucesso (201)
```json
{
  "success": true,
  "message": "Resíduo cadastrado com sucesso!",
  "material": {
    "id": 1,
    "name": "Garrafas de Plástico",
    "category": "Plástico",
    "description": "...",
    "location": "...",
    "quantity": "50kg",
    "status": "pending",
    "status_display": "Aguardando",
    "date": "25/11/2024"
  }
}
```

### Erro (400/500)
```json
{
  "error": "Descrição específica do erro"
}
```

## 🛠️ Troubleshooting

### Material não aparece na lista
1. Verifique se o banco foi criado: `view_db.py`
2. Verifique se o usuário está autenticado
3. Verifique o console para erros JavaScript
4. Limpe o cache do navegador (Ctrl+F5)

### Erro 403 Forbidden
- Usuário não é produtor
- Usuário não está ativo
- Faça login novamente

### Erro 400 Bad Request
- Campo obrigatório faltando
- Categoria inválida
- Descrição muito curta
- Veja a mensagem de erro específica

### Erro 500 Internal Server Error
- Erro no banco de dados
- Verifique os logs do Flask
- Certifique-se que as tabelas foram criadas

## 📞 Próximos Passos

1. **Upload de fotos** - Adicionar imagens do resíduo
2. **GPS** - Localização automática via geolocalização
3. **Agendamento** - Agendar coleta do resíduo
4. **Notificações** - Avisar produtor quando material é aprovado
5. **API Pública** - Integração com plataformas externas

## 📚 Documentação Completa

Para documentação técnica detalhada, consulte: `MATERIAL_REGISTRATION.md`

---

**Status:** ✅ Implementado e Testado  
**Data:** 25/11/2024  
**Versão:** 1.0  
**Ambiente:** Flask + SQLAlchemy + Alpine.js

## 🛂 Admin: CRUD de Usuários (exemplos de uso)

Os endpoints de administração estão disponíveis sob o prefixo `/api/admin/users` e requerem um usuário administrador autenticado. Todas as requisições que alteram estado (POST, PUT, DELETE) requerem o header `X-CSRFToken` com o token disponível no template (`{{ csrf_token() }}`) ou extraído do HTML do dashboard.

Notas rápidas:
- Apenas administradores podem acessar estes endpoints.
- O endpoint de DELETE não permite remover o próprio usuário administrador (proteção aplicada no backend).

Exemplo: obter lista de usuários (GET)

```bash
curl -X GET http://localhost:5000/api/admin/users \
  -b "session=<SEU_COOKIE_DE_SESSAO>"
```

Exemplo: obter um usuário (GET)

```bash
curl -X GET http://localhost:5000/api/admin/users/42 \
  -b "session=<SEU_COOKIE_DE_SESSAO>"
```

Criar usuário (POST) - cURL

```bash
# Extraia o CSRF token do HTML ou use o template para obter \`csrf_token()\` e inclua no header
curl -X POST http://localhost:5000/api/admin/users \
  -H "Content-Type: application/json" \
  -H "X-CSRFToken: <SEU_CSRF_TOKEN>" \
  -b "session=<SEU_COOKIE_DE_SESSAO>" \
  -d '{
    "username": "novo",
    "email": "novo@example.com",
    "password": "senhaSegura123",
    "first_name": "Novo",
    "last_name": "Usuario",
    "tipo": 3,
    "status": "ativo"
  }'
```

Criar usuário (fetch - console do navegador quando logado como admin)

```js
const payload = {
  username: 'novo',
  email: 'novo@example.com',
  password: 'senhaSegura123',
  first_name: 'Novo',
  last_name: 'Usuario',
  tipo: 3,
  status: 'ativo'
};

fetch('/api/admin/users', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
    'X-CSRFToken': document.querySelector('input[name="csrf_token"]').value
  },
  body: JSON.stringify(payload)
}).then(r => r.json()).then(console.log).catch(console.error);
```

Atualizar usuário (PUT)

```bash
curl -X PUT http://localhost:5000/api/admin/users/42 \
  -H "Content-Type: application/json" \
  -H "X-CSRFToken: <SEU_CSRF_TOKEN>" \
  -b "session=<SEU_COOKIE_DE_SESSAO>" \
  -d '{ "first_name": "Alterado", "password": "novaSenha123" }'
```

Remover usuário (DELETE)

```bash
curl -X DELETE http://localhost:5000/api/admin/users/42 \
  -H "X-CSRFToken: <SEU_CSRF_TOKEN>" \
  -b "session=<SEU_COOKIE_DE_SESSAO>"
```

Dicas para trabalhar com CSRF em scripts/tests:
- Se for usar scripts automatizados (test_client no Flask), preferir extrair o `csrf_token` da página HTML retornada pelo servidor de teste e incluir no header `X-CSRFToken`.
- Em ambientes de CI é comum desabilitar CSRF apenas para testes (configuração `WTF_CSRF_ENABLED = False` no `testing`), mas evite isso em ambientes reais.

Se quiser, eu adiciono exemplos automatizados em `test_admin_users.py` usando o `Flask` test_client para criar/editar/remover usuários em ambiente de teste.

***
