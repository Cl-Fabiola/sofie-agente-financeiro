# Código da Aplicação

Esta pasta contém o código do seu agente financeiro **Sofie**.

---

## Estrutura Sugerida

```
src/
├── app.py              # Aplicação principal (Streamlit)
├── agente.py           # Lógica do agente (respostas financeiras e sociais)
├── config.py           # Configurações internas (ex: caminhos de dados)
└── requirements.txt    # Dependências
```

---

## Exemplo de requirements.txt

```
streamlit
pandas
```

> Observação: não há dependência de OpenAI ou serviços pagos.  
> Todo o funcionamento é baseado em dados locais (`data/`).

---

## Como Rodar

1. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```

2. Execute a aplicação:
   ```bash
   streamlit run src/app.py
   ```

3. Acesse no navegador:
   ```
   http://localhost:8501
   ```

---

## Observação

- O arquivo `agente.py` contém toda a lógica de análise financeira e verificação de benefícios sociais.  
- O arquivo `app.py` é a interface em Streamlit que conecta o usuário ao agente.  
- O arquivo `config.py` pode ser usado para guardar parâmetros internos (como caminhos de arquivos), mas não contém chaves de API.  
```

---
