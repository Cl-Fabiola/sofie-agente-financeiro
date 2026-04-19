# Documentação Técnica da SOFIE

## 1. Dados Utilizados

A SOFIE utiliza arquivos estruturados armazenados na pasta `data`, contendo informações simuladas e dados públicos oficiais sobre benefícios sociais.

| Arquivo                  | Formato | Utilização no Agente                                                                 |
|---------------------------|---------|--------------------------------------------------------------------------------------|
| transacoes.csv            | CSV     | Analisar padrão de gastos do usuário e identificar categorias com maior impacto       |
| perfil_usuario.json       | JSON    | Armazenar renda, composição familiar, idade e vínculo profissional                   |
| beneficios_sociais.json   | JSON    | Verificar critérios de elegibilidade e informar benefícios compatíveis                |
| metas_financeiras.json    | JSON    | Sugerir metas simples de economia com base na renda e nas despesas                    |

> Todos os dados são simulados para fins educacionais, com exceção das informações públicas sobre benefícios sociais, que possuem fonte oficial indicada.

---

## 2. Adaptações nos Dados

Os dados mockados foram adaptados para melhorar a capacidade de validação automática e reduzir ambiguidades na interpretação pelo modelo de linguagem.

**Principais adaptações realizadas:**
- Conversão de critérios textuais em campos estruturados:
  - `renda_per_capita_max`
  - `idade_minima`
- Inclusão de campos booleanos:
  - `vinculo_formal_obrigatorio`
  - `exige_cadunico`
- Padronização de valores monetários no formato numérico (float)  
- Inclusão obrigatória do campo `fonte` com link oficial  
- Separação por tipo de benefício:
  - Programa Social  
  - Benefício Assistencial  
  - Benefício Trabalhista  

Essa modelagem permite que o agente realize comparações lógicas antes de gerar a resposta, reduzindo o risco de alucinação e aumentando a confiabilidade das informações fornecidas.

---

## 3. Estratégia de Integração

### 3.1 Como os dados são carregados
- Arquivos CSV e JSON são carregados no início da execução do sistema utilizando:
  - **pandas** para leitura de arquivos CSV  
  - Biblioteca padrão **json** para leitura de arquivos JSON  
- Os dados permanecem em memória durante a sessão e são consultados dinamicamente a cada interação.

### 3.2 Como os dados são usados no prompt
A integração segue uma estratégia híbrida baseada em **controle de contexto estruturado**:

**1. System Prompt**
- Define a persona da SOFIE (consultiva, inclusiva, educativa e empática)  
- Restrições para uso exclusivo da base local  
- Instrução explícita para não inventar informações  
- Orientação para admitir quando não houver dados suficientes  
- Linguagem simples e acessível  

**2. Consulta Dinâmica**
- O sistema identifica a intenção (ex: consulta de benefício ou análise de gastos)  
- Filtra dados relevantes nos arquivos locais  
- Monta um contexto estruturado  
- Esse contexto é enviado junto com a pergunta ao modelo  

> O modelo não possui acesso livre aos dados — responde apenas com base nas informações estruturadas fornecidas.

---

## 4. Garantia de Confiabilidade

Os dados estruturados são enviados ao modelo apenas após:
- Validação lógica dos critérios  
- Cálculo automático da renda per capita  
- Comparação com limites definidos na base  
- Verificação de campos obrigatórios  

Essa arquitetura reduz significativamente o risco de respostas incorretas ou inventadas, garantindo que a SOFIE opere com base exclusivamente na base de conhecimento local.

---

## 5. Objetivo Social do Sistema

A SOFIE foi projetada para:
- Apoiar famílias em situação de vulnerabilidade  
- Orientar jovens iniciando a vida profissional  
- Auxiliar famílias com crianças atípicas ou doenças graves  
- Promover educação financeira acessível  
- Facilitar o acesso a direitos sociais básicos  

O sistema prioriza **clareza, inclusão e responsabilidade informacional**.
