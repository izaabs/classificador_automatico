# Projeto de Análise de Incidentes - Classificador Automático

def classificar_tipo(texto):
    if "pagamento" in texto:
        return "Pagamento"
    elif "timeout" in texto:
        return "Sistema"
    else:
        return "Outros"
    
def classificar_prioridade(texto):
    if "pagamento" in texto:
        return "Alta"
    elif "timeout" in texto:
        return "Média"
    else:
        return "Baixa"
    
def analisar_incidente(texto):
    tipo = classificar_tipo(texto)
    prioridade = classificar_prioridade(texto)

    print("Análise do incidente:")
    print("Descrição:", texto)
    print(f"Tipo do incidente: {tipo}")
    print(f"Prioridade do incidente: {prioridade}")


# Exemplo de uso
analisar_incidente("erro timeout no pagamento")