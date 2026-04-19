markdown
# Exemplos e Referências

Esta pasta contém exemplos de implementação para cada etapa do agente **Sofia**.

---

## Vídeos de Referência

> 🎬 Em breve serão disponibilizados vídeos demonstrando a implementação completa de cada etapa, com foco no raciocínio por trás de cada decisão.

| Etapa                | Descrição                                      | Link       |
|----------------------|------------------------------------------------|------------|
| Documentação         | Como definir o caso de uso e arquitetura        | [em breve] |
| Base de Conhecimento | Como usar os dados mockados                     | [em breve] |
| Prompts              | Como criar prompts eficazes                     | [em breve] |
| Aplicação            | Como criar o agente funcional com Streamlit     | [em breve] |
| Métricas             | Como avaliar a qualidade das respostas          | [em breve] |
| Pitch                | Como apresentar sua solução                     | [em breve] |

---

## Exemplos de Implementação Simples

Confira nesta pasta alguns exemplos básicos de uso do agente Sofia:

- `exemplo_gastos.py` → Demonstra análise de déficit ou superávit financeiro.  
- `exemplo_beneficios.py` → Verifica elegibilidade para benefícios sociais.  
- `exemplo_fora_escopo.py` → Mostra resposta a perguntas fora do escopo.  
- `exemplo_info_sensivel.py` → Demonstra resposta segura a solicitações de dados privados.  
- `exemplo_dashboard.py` → Exemplo de dashboard interativo em Streamlit.

---

## Exemplos de Uso da Sofie

### 1. Exemplo de Análise Financeira

```
=== PERFIL DO USUÁRIO ===
Renda Mensal: R$ 1.800
Dependentes: 2
Inscrito no CadÚnico: Sim

=== RESUMO DE GASTOS ===
Alimentação: R$ 750
Transporte: R$ 400
Moradia: R$ 500
Lazer: R$ 250
Total: R$ 1.900

Tarefa:
- Analise a situação financeira
- Sugira metas simples de economia
```

**Resposta esperada:**  
"Maria, seus gastos estão um pouco acima da renda. Se reduzirmos R$50 no lazer, já conseguimos equilibrar. Guardando esse valor mensalmente, em um ano você terá R$600 para iniciar sua reserva."

---

### 2. Exemplo de Verificação de Benefícios Sociais

```
=== PERFIL DO USUÁRIO ===
Renda Per Capita: R$ 180
Idade: 35 anos
Vínculo Formal: Não
Inscrito no CadÚnico: Sim

=== BENEFÍCIOS DISPONÍVEIS ===
Bolsa Família → Renda per capita máxima: R$ 218
BPC → Idade mínima: 65 anos ou deficiência
```

**Resposta esperada:**  
"Maria, você tem direito ao Bolsa Família, pois sua renda per capita é de R$180 e está inscrita no CadÚnico. O BPC não se aplica porque você não tem 65 anos nem deficiência."

---

### 3. Exemplo de Orientação de Metas Financeiras

```
=== METAS FINANCEIRAS ===
Reserva de emergência: Meta R$ 5.400, Atual R$ 1.800
Casa própria: Meta R$ 20.000, Atual R$ 0
Educação dos filhos: Meta R$ 3.000, Atual R$ 500
```

**Resposta esperada:**  
"Maria, você já alcançou 33% da reserva de emergência. Se guardar R$100 por mês, em menos de 3 anos terá o valor completo. Depois disso, podemos começar a juntar para a entrada da casa própria."

---

### 4. Exemplo de Consciência Financeira

```
=== PERFIL DO USUÁRIO ===
Renda Mensal: R$ 2.100
Gastos Fixos: R$ 2.270
Saldo Mensal: -R$ 170
```

**Resposta esperada:**  
"Maria, hoje seus gastos estão R$170 acima da renda. Se reduzirmos R$50 no supermercado e renegociarmos a internet, já conseguimos equilibrar. O importante é começar devagar: cada pequeno ajuste abre espaço para você construir sua reserva."
```

---

