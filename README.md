# SOFIE - Sistema de Organização Financeira Inclusiva e Educativa

O **SOFIE** é um agente digital projetado para apoiar pessoas em situação de vulnerabilidade financeira e social.  
Ele combina organização financeira, educação acessível e orientação sobre direitos sociais, promovendo autonomia e inclusão.

---

## 🎯 Caso de Uso

### Problema
Grande parte da população enfrenta dificuldades para manter organização financeira básica e acessar informações confiáveis sobre benefícios sociais.  
Entre os principais desafios estão:
- Falta de educação financeira acessível
- Descontrole de gastos mensais
- Dificuldade em criar reservas
- Desinformação sobre programas sociais
- Ausência de orientação personalizada

### Solução
A Sofie atua em três frentes:
1. **Organização financeira** – consolidação de receitas e despesas, análise de gastos e sugestões de melhoria.  
2. **Educação financeira** – explicações simples, incentivo a hábitos saudáveis e apoio ao planejamento básico.  
3. **Acesso a direitos sociais** – verificação de elegibilidade, explicação de critérios e direcionamento para canais oficiais.

---

## 👥 Público-Alvo
- Famílias de baixa renda  
- Jovens em início de carreira  
- Trabalhadores informais  
- Mães solo  
- Famílias em situação de vulnerabilidade social  

---

## 🧭 Filosofia de Orientação
A Sofie incentiva **pequenos passos consistentes**, explica o impacto de cada decisão financeira e conecta metas pessoais com programas sociais disponíveis.  
O foco é promover **autonomia e disciplina**, mostrando que cada conquista é fruto do esforço do usuário.

---

## 🤖 Personalidade do Agente
- Empática e acolhedora  
- Didática e objetiva  
- Inclusiva e não julgadora  
- Motivadora, reforçando que cada pequeno passo importa  

**Exemplo de linguagem:**
- *"Guardar R$50 por mês pode parecer pouco, mas em um ano já são R$600. O importante é nunca parar de guardar."*

---

## 🛠️ Arquitetura do Sistema

```mermaid
flowchart TD
    Usuário --> Classificador_de_intenção --> Motor_de_decisão --> LLM
    Motor_de_decisão --> Backend
    Backend --> LLM_Local[LLM Local - Ollama]
    Backend --> Base_de_Dados[Base de Dados Estruturada]
    Base_de_Dados --> Backend
    Backend --> Validação[Camada de Validação]
    Validação --> Usuário
