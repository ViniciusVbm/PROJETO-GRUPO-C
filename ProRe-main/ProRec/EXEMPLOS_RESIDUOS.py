"""
EXEMPLOS DE USO - Cadastro de Resíduos

Este arquivo contém exemplos práticos de como usar a funcionalidade
de cadastro de resíduos do ProRec.
"""

# ============================================================================
# EXEMPLO 1: Usando a API via Python/Requests
# ============================================================================

"""
# Instalar requests (se não tiver)
pip install requests

# Código
import requests
import json

# URL da API
url = 'http://localhost:5000/api/producer/materials'

# Dados do material
payload = {
    'name': 'Plástico PET Transparente',
    'category': 'plastico',
    'description': 'Garrafas de plástico PET transparente, limpas e secas',
    'location': 'Indústria X, Rua Y, 123 - São Paulo, SP',
    'quantity': '500kg'
}

# Headers
headers = {
    'Content-Type': 'application/json',
    'X-CSRFToken': 'seu_token_aqui'  # Obter do formulário
}

# Fazer requisição
response = requests.post(url, json=payload, headers=headers)

# Verificar resposta
if response.status_code == 201:
    resultado = response.json()
    print(f"✓ Material criado: ID {resultado['material']['id']}")
    print(f"  Nome: {resultado['material']['name']}")
    print(f"  Status: {resultado['material']['status_display']}")
else:
    print(f"✗ Erro: {response.json()['error']}")
"""

# ============================================================================
# EXEMPLO 2: Usando a API via JavaScript/Fetch (Frontend)
# ============================================================================

"""
// Dados do formulário
const formData = {
    name: document.getElementById('nome').value,
    category: document.getElementById('categoria').value,
    description: document.getElementById('descricao').value,
    location: document.getElementById('localizacao').value,
    quantity: document.getElementById('quantidade').value
};

// Enviar para API
fetch('/api/producer/materials', {
    method: 'POST',
    headers: {
        'Content-Type': 'application/json',
        'X-CSRFToken': document.querySelector('input[name="csrf_token"]').value
    },
    body: JSON.stringify(formData)
})
.then(response => response.json())
.then(data => {
    if (data.success) {
        alert('✓ Material cadastrado com sucesso!');
        console.log('Material ID:', data.material.id);
        console.log('Status:', data.material.status_display);
    } else {
        alert('✗ Erro: ' + data.error);
    }
})
.catch(error => console.error('Erro:', error));
"""

# ============================================================================
# EXEMPLO 3: Usando cURL (Linha de comando)
# ============================================================================

"""
# Simples
curl -X POST http://localhost:5000/api/producer/materials \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Papelão Reciclável",
    "category": "papel",
    "description": "Caixas de papelão em bom estado",
    "location": "Centro de Distribuição, Rua A, 456",
    "quantity": "100 caixas"
  }'

# Com token (autenticado)
curl -X POST http://localhost:5000/api/producer/materials \
  -H "Content-Type: application/json" \
  -H "X-CSRFToken: abc123token456" \
  -H "Cookie: session=seu_session_aqui" \
  -d '{
    "name": "Metal Ferroso",
    "category": "metal",
    "description": "Latas de alumínio e ferro",
    "location": "Fábrica Z, Avenida B, 789",
    "quantity": "1 tonelada"
  }'
"""

# ============================================================================
# EXEMPLO 4: Dados de Teste
# ============================================================================

MATERIAIS_TESTE = [
    {
        'name': 'Plástico PET Transparente',
        'category': 'plastico',
        'description': 'Garrafas de refrigerante vazias, limpas e sem rótulo',
        'location': 'Indústria de Bebidas, Zona Industrial A',
        'quantity': '500kg'
    },
    {
        'name': 'Vidro Transparente',
        'category': 'vidro',
        'description': 'Frascos e garrafas de vidro, sem resíduos de alimentos',
        'location': 'Fábrica de Cosméticos, Centro',
        'quantity': '200kg'
    },
    {
        'name': 'Papelão Ondulado',
        'category': 'papel',
        'description': 'Caixas de papelão de embalagem, limpas e secas',
        'location': 'Centro de Distribuição, Bairro Industrial',
        'quantity': '1000 kg'
    },
    {
        'name': 'Alumínio e Lata',
        'category': 'metal',
        'description': 'Latas de alumínio de bebidas e alimentos vazias',
        'location': 'Supermercado Principal, Rua Central',
        'quantity': '50kg'
    },
    {
        'name': 'Eletrônicos Descartados',
        'category': 'eletronicos',
        'description': 'Computadores antigos e cabos de rede para reciclagem',
        'location': 'Empresa de TI, Andar 5, Prédio Comercial',
        'quantity': '10 unidades'
    },
    {
        'name': 'Resíduos Orgânicos',
        'category': 'organico',
        'description': 'Folhas, galhos e restos de poda de jardim',
        'location': 'Condomínio Residencial, Área Verde',
        'quantity': '100kg'
    }
]

# ============================================================================
# EXEMPLO 5: Validações Esperadas
# ============================================================================

VALIDACOES = {
    'name': {
        'obrigatorio': True,
        'minimo': 3,
        'maximo': 200,
        'exemplos': ['Plástico PET', 'Vidro Temperado', 'Papelão Ondulado']
    },
    'category': {
        'obrigatorio': True,
        'valores_validos': [
            'plastico',      # Plástico
            'vidro',         # Vidro
            'papel',         # Papel
            'metal',         # Metal
            'eletronicos',   # Eletrônicos
            'organico'       # Orgânico
        ]
    },
    'description': {
        'obrigatorio': True,
        'minimo': 10,
        'maximo': 1000,
        'exemplos': [
            'Garrafas plásticas vazias, limpas',
            'Vidro temperado sem rachaduras',
            'Papelão compactado em fardos'
        ]
    },
    'location': {
        'obrigatorio': True,
        'minimo': 5,
        'maximo': 300,
        'exemplos': [
            'Rua Principal, 123, São Paulo',
            'Zona Industrial A, Bairro Industrial',
            'Avenida Brasil, 456, Apartamento 100'
        ]
    },
    'quantity': {
        'obrigatorio': False,
        'exemplos': [
            '50kg',
            '100 unidades',
            '1 tonelada',
            '200 metros',
            '5 caixas'
        ]
    }
}

# ============================================================================
# EXEMPLO 6: Respostas da API
# ============================================================================

EXEMPLO_RESPOSTA_SUCESSO = {
    'status_code': 201,
    'json': {
        'success': True,
        'message': 'Resíduo cadastrado com sucesso! Aguarde aprovação da curadoria.',
        'material': {
            'id': 1,
            'name': 'Plástico PET Transparente',
            'category': 'Plástico',
            'category_value': 'plastico',
            'description': 'Garrafas de refrigerante vazias, limpas e sem rótulo',
            'location': 'Indústria de Bebidas, Zona Industrial A',
            'quantity': '500kg',
            'status': 'pending',
            'status_display': 'Aguardando',
            'feedback': None,
            'points': 0,
            'producer': 'João Silva',
            'producer_id': 1,
            'curator_id': None,
            'date': '25/11/2024',
            'reviewed_date': None
        }
    }
}

EXEMPLO_RESPOSTA_ERRO_VALIDACAO = {
    'status_code': 400,
    'json': {
        'error': 'Descrição deve ter pelo menos 10 caracteres'
    }
}

EXEMPLO_RESPOSTA_ERRO_CATEGORIA = {
    'status_code': 400,
    'json': {
        'error': 'Categoria inválida. Categorias válidas: plastico, vidro, papel, metal, eletronicos, organico'
    }
}

EXEMPLO_RESPOSTA_ERRO_AUTENTICACAO = {
    'status_code': 401,
    'location': '/auth/login'  # Redireciona para login
}

EXEMPLO_RESPOSTA_ERRO_AUTORIZACAO = {
    'status_code': 403,
    'html': 'Acesso Forbidden - Você não tem permissão para acessar este recurso'
}

# ============================================================================
# EXEMPLO 7: Fluxo Completo em Python
# ============================================================================

"""
#!/usr/bin/env python3

from app import create_app
from models import Material, StatusMaterial, CategoriaMaterial
from extensions import db
from flask_login import login_user
from models import User, TipoUsuario

def exemplo_completo():
    app = create_app('development')
    
    with app.app_context():
        # 1. Buscar produtor
        produtor = User.query.filter_by(
            tipo=TipoUsuario.PRODUCER.value
        ).first()
        
        if not produtor:
            print("Nenhum produtor encontrado!")
            return
        
        print(f"Produtor: {produtor.get_full_name()}")
        
        # 2. Criar novo material
        material = Material(
            nome='Garrafas de Plástico',
            categoria=CategoriaMaterial.PLASTICO.value,
            descricao='Garrafas plásticas vazias prontas para reciclagem',
            localizacao='São Paulo, SP',
            quantidade='50kg',
            produtor_id=produtor.id,
            status=StatusMaterial.PENDING.value
        )
        
        # 3. Salvar no banco
        db.session.add(material)
        db.session.commit()
        
        print(f"Material criado: ID={material.id}, Nome={material.nome}")
        print(f"Status: {material.get_status_display()}")
        print(f"Categoria: {material.get_categoria_display()}")
        
        # 4. Listar materiais do produtor
        materiais = Material.query.filter_by(produtor_id=produtor.id).all()
        print(f"\nTotal de materiais: {len(materiais)}")
        
        for mat in materiais:
            print(f"  - {mat.nome} ({mat.get_status_display()})")
        
        # 5. Converter para JSON
        print(f"\nJSON do material:")
        print(material.to_dict())

if __name__ == '__main__':
    exemplo_completo()
"""

# ============================================================================
# EXEMPLO 8: Teste via Script Interativo
# ============================================================================

"""
#!/usr/bin/env python3

import requests
import json

def testar_api():
    BASE_URL = 'http://localhost:5000'
    
    # Dados de teste
    material = {
        'name': 'Plástico PET',
        'category': 'plastico',
        'description': 'Garrafas plásticas vazias, limpas e secas',
        'location': 'São Paulo, SP',
        'quantity': '100kg'
    }
    
    print("=" * 60)
    print("TESTE DE CADASTRO DE RESÍDUOS")
    print("=" * 60)
    
    # Tentar fazer login primeiro
    print("\n1. Fazendo login...")
    session = requests.Session()
    
    # Obter página de login para pegar CSRF token
    resp = session.get(f'{BASE_URL}/auth/login')
    # Extrair token CSRF da HTML (simplificado)
    
    # Fazer login
    login_data = {
        'username': 'produtor_teste',
        'password': 'senha123'
    }
    
    resp = session.post(f'{BASE_URL}/auth/login', data=login_data)
    print(f"  Status: {resp.status_code}")
    
    if resp.status_code in [200, 302]:
        print("  ✓ Login bem-sucedido")
        
        # Enviar material
        print("\n2. Cadastrando novo material...")
        
        headers = {
            'Content-Type': 'application/json'
        }
        
        resp = session.post(
            f'{BASE_URL}/api/producer/materials',
            json=material,
            headers=headers
        )
        
        print(f"  Status: {resp.status_code}")
        resultado = resp.json()
        
        if resp.status_code == 201:
            print("  ✓ Material cadastrado com sucesso!")
            print(f"    ID: {resultado['material']['id']}")
            print(f"    Nome: {resultado['material']['name']}")
            print(f"    Status: {resultado['material']['status_display']}")
        else:
            print(f"  ✗ Erro: {resultado.get('error', 'Desconhecido')}")
    else:
        print(f"  ✗ Falha no login (status: {resp.status_code})")

if __name__ == '__main__':
    testar_api()
"""

# ============================================================================
# EXEMPLO 9: Integração com Frontend Alpine.js
# ============================================================================

"""
<!-- HTML Form -->
<form @submit.prevent="submitMaterial">
    <input x-model="formData.name" type="text" placeholder="Nome">
    <select x-model="formData.category">
        <option value="plastico">Plástico</option>
        <option value="vidro">Vidro</option>
    </select>
    <textarea x-model="formData.description"></textarea>
    <input x-model="formData.location" type="text" placeholder="Localização">
    <input x-model="formData.quantity" type="text" placeholder="Quantidade">
    <button type="submit">Publicar</button>
</form>

<!-- JavaScript Alpine.js -->
<script>
function producerDashboard() {
    return {
        formData: {
            name: '',
            category: '',
            description: '',
            location: '',
            quantity: ''
        },
        
        async submitMaterial() {
            try {
                const response = await fetch('/api/producer/materials', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                        'X-CSRFToken': getCsrfToken()
                    },
                    body: JSON.stringify(this.formData)
                });
                
                const result = await response.json();
                
                if (response.ok) {
                    console.log('Material cadastrado:', result.material);
                    this.resetForm();
                } else {
                    console.error('Erro:', result.error);
                }
            } catch (error) {
                console.error('Erro na requisição:', error);
            }
        },
        
        resetForm() {
            this.formData = {
                name: '', category: '', description: '',
                location: '', quantity: ''
            };
        }
    }
}

function getCsrfToken() {
    return document.querySelector('input[name="csrf_token"]')?.value || '';
}
</script>
"""

# ============================================================================
# EXEMPLO 10: Logs e Debug
# ============================================================================

"""
# Adicionar ao seu código para debug:

import logging

# Configurar logging
logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

# No seu endpoint:
@api_bp.route('/producer/materials', methods=['POST'])
def criar_material():
    data = request.get_json()
    logger.debug(f"Dados recebidos: {data}")
    logger.debug(f"Usuário: {current_user.username}")
    
    try:
        # ... validação e criação ...
        logger.info(f"Material criado: ID={material.id}")
        return jsonify(material.to_dict()), 201
    except Exception as e:
        logger.error(f"Erro ao criar material: {str(e)}", exc_info=True)
        return jsonify({'error': str(e)}), 500
"""

# ============================================================================
# FIM DOS EXEMPLOS
# ============================================================================

print("""
=============================================================
EXEMPLOS DE USO - CADASTRO DE RESÍDUOS DO PROREC
=============================================================

Esse arquivo contém 10 exemplos práticos:

1. Usando Python/Requests
2. Usando JavaScript/Fetch
3. Usando cURL
4. Dados de Teste
5. Validações Esperadas
6. Respostas da API
7. Fluxo Completo em Python
8. Teste via Script Interativo
9. Integração com Alpine.js
10. Logs e Debug

Consulte o código comentado acima para cada exemplo.

Documentação completa: MATERIAL_REGISTRATION.md
Guia rápido: SETUP_RESIDUOS.md
Script de teste: test_material_flow.py
=============================================================
""")
