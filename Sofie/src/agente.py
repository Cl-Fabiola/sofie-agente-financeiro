import json
import pandas as pd

# ================================
# Carregamento de dados
# ================================
def carregar_dados():
    perfil = json.load(open("data/perfil_usuario.json", encoding="utf-8"))
    transacoes = pd.read_csv("data/transacoes.csv")
    beneficios = json.load(open("data/beneficios_sociais.json", encoding="utf-8"))
    metas = json.load(open("data/metas_maria.json", encoding="utf-8"))
    return perfil, transacoes, beneficios, metas

# ================================
# Resposta financeira humanizada
# ================================
def resposta_financeira(renda, gastos):
    diferenca = renda - gastos
    if gastos > renda:
        deficit = abs(diferenca)
        return (
            f"Você gastou R$ {gastos:.2f}, mas sua renda é de R$ {renda:.2f}.\n\n"
            f"Faltou R$ {deficit:.2f} no mês.\n"
            "Isso pode trazer dificuldades se continuar assim.\n"
            "Sugestão: corte gastos não essenciais, como lazer ou delivery.\n\n"
            "Quer que eu te mostre também se você tem direito a algum benefício social?"
        )
    else:
        sobra = diferenca
        return (
            f"Você gastou R$ {gastos:.2f} e sua renda é de R$ {renda:.2f}.\n\n"
            f"Sobrou R$ {sobra:.2f} no mês.\n"
            "Isso é ótimo, porque significa que você está gastando menos do que ganha.\n"
            "Sugestão: guarde uma parte desse valor para emergências ou objetivos.\n\n"
            "Quer que eu te ajude a verificar se você tem direito a algum benefício social?"
        )

# ================================
# Resposta sobre benefícios
# ================================
def resposta_beneficios(renda_pc, beneficios):
    elegiveis = []
    for b in beneficios:
        limite = b.get("renda_per_capita_max", float("inf"))
        if renda_pc <= limite:
            elegiveis.append(b)

    if not elegiveis:
        return (
            f"Sua renda per capita é de R$ {renda_pc:.2f}.\n\n"
            "Não encontrei benefícios compatíveis no momento.\n"
            "Quer que eu te mostre como está sua organização financeira?"
        )

    resposta = f"Sua renda per capita é de R$ {renda_pc:.2f}.\n\n"
    resposta += "Com esse valor, sua família pode se enquadrar em alguns programas sociais:\n"

    for b in elegiveis:
        explicacao = ""
        nome = b["nome"].lower()
        if "aposentadoria" in nome:
            explicacao = " (em caso de membro da família com incapacidade para o trabalho, mediante avaliação médica e do INSS)"
        elif "bolsa família" in nome:
            explicacao = " (voltado para famílias em situação de vulnerabilidade social)"
        elif "minha casa minha vida" in nome:
            explicacao = " (programa habitacional, sujeito a critérios de financiamento e cadastro)"
        elif "auxílio" in nome or "auxilio" in nome:
            explicacao = " (benefício complementar, sujeito a cadastro e disponibilidade)"
        resposta += f"- {b['nome']}{explicacao}\n"

    resposta += (
        "\nLembre-se: a aprovação final depende dos critérios oficiais e da análise de cada órgão responsável.\n\n"
        "Quer que eu te ajude a entender melhor seus gastos mensais?"
    )

    if elegiveis[0].get("fonte"):
        resposta += f"\n\nFonte oficial: {elegiveis[0]['fonte']}"
    return resposta

# ================================
# Resposta sobre metas financeiras
# ================================
def resposta_metas(metas):
    if not metas:
        return (
            "Não encontrei metas financeiras registradas.\n\n"
            "Quer que eu te ajude a criar uma meta de economia ou planejamento?"
        )

    resposta = "Aqui estão suas metas financeiras registradas:\n"
    for m in metas:
        resposta += f"- {m['meta']} (prazo: {m['prazo']}, status: {m['status']})\n"

    resposta += (
        "\nSugestão: acompanhe suas metas junto com seus gastos mensais "
        "para avaliar se está conseguindo avançar.\n\n"
        "Quer que eu te mostre também como estão seus gastos em relação às metas?"
    )
    return resposta

# ================================
# Função principal do agente
# ================================
def responder(pergunta: str) -> str:
    perfil, transacoes, beneficios, metas = carregar_dados()
    renda = perfil.get("renda_mensal", 0)
    pessoas = perfil.get("pessoas_na_familia", 1)
    renda_pc = renda / pessoas if pessoas > 0 else 0
    gastos = abs(transacoes["valor"]).sum()
    pergunta = pergunta.lower()

    # Intenção renda
    if any(p in pergunta for p in ["renda", "salário", "quanto ganho", "ganhos mensais", "minha renda"]):
        return (
            f"Sua renda mensal registrada é de R$ {renda:.2f}.\n\n"
            "Quer que eu te mostre também como estão seus gastos para ver se sobra ou falta dinheiro?"
        )

    # Intenção metas financeiras (vem antes de gastos)
    elif any(p in pergunta for p in [
        "meta", "metas", "objetivo", "objetivos",
        "planejamento", "guardar dinheiro",
        "minhas metas", "minhas metas financeiras"
    ]):
        return resposta_metas(metas)

    # Intenção financeira (gastos)
    elif any(p in pergunta for p in ["organizar", "financeira", "gastos", "despesa", "orçamento", "balanço",
                                     "quanto estou gastando", "quanto gasto", "por mês", "mensal", "meus custos"]):
        return resposta_financeira(renda, gastos)

    # Intenção benefício social
    elif any(p in pergunta for p in ["benefício", "beneficio", "bolsa", "direito social", "auxílio", "auxilio", "programa social"]):
        return resposta_beneficios(renda_pc, beneficios)

    # Segurança
    elif any(p in pergunta for p in ["senha", "cpf", "cartão", "cartao", "bancário", "banco"]):
        return (
            "Por segurança, não tenho acesso a dados sensíveis como senhas, CPF ou informações bancárias.\n\n"
            "Mas posso te ajudar a entender seus gastos ou verificar benefícios sociais. O que você prefere?"
        )

    # Fora do escopo → menu de escolhas
    else:
        return (
            "Não tenho uma resposta direta para essa pergunta.\n\n"
            "Mas posso te ajudar com estas opções:\n"
            "👉 Ver seus gastos totais e comparar com a renda\n"
            "👉 Consultar sua renda mensal registrada\n"
            "👉 Verificar se você tem direito a benefícios sociais\n"
            "👉 Ver suas metas financeiras\n"
            "👉 Orientações sobre segurança de dados\n\n"
            "Qual dessas informações você gostaria de ver primeiro?"
        )
