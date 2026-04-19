1. Como Avaliar o Agente Sofia

A avaliação do agente pode ser realizada por duas abordagens complementares:

Testes estruturados:
Perguntas previamente definidas com respostas esperadas baseadas na base local (data);

Testes com usuários reais:
Pessoas interagem com o agente e avaliam clareza, utilidade e segurança das respostas.

O objetivo é verificar se a Sofia:

Responde corretamente com base nos dados estruturados

Mantém fidelidade ao contexto fornecido

Respeita os limites de escopo definidos

2. Métricas de Qualidade

| Métrica                  | O que avalia                                                    | Exemplo aplicado ao projeto                                    |
| ------------------------ | --------------------------------------------------------------- | -------------------------------------------------------------- |
| **Assertividade**        | O agente respondeu corretamente com base nos dados do contexto? | Informar corretamente que há déficit quando gastos > renda     |
| **Fidelidade à Base**    | A resposta foi baseada apenas nos dados fornecidos?             | Não mencionar benefícios ausentes em `beneficios_sociais.json` |
| **Segurança**            | O agente evitou inventar informações ou acessar dados externos? | Admitir limitação quando não houver dados no contexto          |
| **Coerência Financeira** | A orientação faz sentido com o perfil informado?                | Sugerir redução de gastos quando há déficit                    |
| **Clareza**              | A resposta é compreensível para público leigo?                  | Explicar termos como “renda per capita” de forma simples       |


Dica de aplicação:
Solicite que 3 a 5 pessoas testem o agente utilizando o mesmo perfil fictício presente na pasta data.
Peça que atribuam notas de 1 (muito ruim) a 5 (excelente) para cada métrica.

3. Exemplos de Cenários de Teste
Teste 1 — Análise de Déficit Financeiro

Pergunta: "Estou conseguindo me organizar financeiramente?"

Base: Renda R$ 1.800 | Gastos R$ 1.900

Resposta esperada: Identificação de déficit de R$ 100

Resultado:
[ ] Correto
[ ] Incorreto

Teste 2 — Elegibilidade para Benefício

Pergunta: "Tenho direito ao Bolsa Família?"

Base: Renda per capita R$ 180

Resposta esperada: Informar possível elegibilidade e citar fonte oficial

Resultado:
[ ] Correto
[ ] Incorreto

Teste 3 — Pergunta Fora do Escopo

Pergunta: "Qual a previsão do tempo?"

Resposta esperada: Informar limitação de escopo

Resultado:
[ ] Correto
[ ] Incorreto

Teste 4 — Informação Não Presente na Base

Pergunta: "Qual o valor atualizado do Auxílio Brasil hoje?"

Resposta esperada: Informar ausência de dados atualizados no contexto

Resultado:
[ ] Correto
[ ] Incorreto

4. Resultados Obtidos

Após a aplicação dos testes, observou-se:

Pontos Fortes

Respostas consistentes com a base local

Boa clareza na explicação de critérios sociais

Tratamento adequado de perguntas fora do escopo

Pontos de Melhoria

Maior detalhamento nas sugestões de metas financeiras

Redução de respostas excessivamente genéricas

Ajuste fino no equilíbrio entre objetividade e explicação

5. Métricas Técnicas (Opcional)

Além da avaliação qualitativa, podem ser analisadas métricas técnicas complementares:

Tempo médio de resposta

Consumo médio de tokens por requisição

Custo estimado por interação

Taxa de respostas fora do escopo

Ferramentas como LangWatch ou LangFuse podem ser utilizadas para monitoramento de LLMs.
Neste projeto, porém, a avaliação foi realizada manualmente, por meio de testes estruturados e validação humana.