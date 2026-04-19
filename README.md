# 📊 Classificador Automático de Incidentes

Projeto simples em Python para classificar incidentes com base em palavras-chave.

## 🚀 Como funciona

O sistema analisa um texto e define:

- **Tipo do incidente**
- **Prioridade**

### Regras:

- Se tiver "pagamento" → Tipo: Pagamento | Prioridade: Alta  
- Se tiver "timeout" → Tipo: Sistema | Prioridade: Média  
- Caso contrário → Tipo: Outros | Prioridade: Baixa  

## ▶️ Como executar

No terminal, rode:

```bash
python main.py
```

## 💻 Exemplo

Entrada:

```bash
analisar_incidente("erro timeout no pagamento")
```

Saída:

```bash
Análise do incidente:
Descrição: erro timeout no pagamento
Tipo do incidente: Pagamento
Prioridade do incidente: Alta
```

## 📌 Observação

A ordem das regras importa.
Se o texto tiver "pagamento" e "timeout", ele será classificado como Pagamento, pois essa verificação vem primeiro.
