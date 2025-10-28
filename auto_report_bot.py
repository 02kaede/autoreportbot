import os
import glob
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime

# =========================
# CONFIGURAÇÕES DE SAÍDA
# =========================

PASTA_DOCUMENTOS = os.path.join(os.path.expanduser("~"), "Documents")
PASTA_SAIDA = os.path.join(PASTA_DOCUMENTOS, "AutoReportBot_Output")

ARQUIVO_RELATORIO = os.path.join(PASTA_SAIDA, "relatorio_resumo.txt")
ARQUIVO_GRAFICO = os.path.join(PASTA_SAIDA, "grafico_vendas.png")

# Nomes esperados de colunas
COL_DATA = "data"
COL_VENDEDOR = "vendedor"
COL_VALOR = "valor"


def garantir_pasta_saida():
    try:
        if not os.path.exists(PASTA_SAIDA):
            os.makedirs(PASTA_SAIDA)
    except PermissionError:
        print("❌ Sem permissão para criar a pasta de saída.")
        print(f"Tente rodar o script em uma pasta comum (Área de Trabalho, Documentos, etc.).")
        print(f"Destino atual que falhou: {PASTA_SAIDA}")
        exit(1)
    except Exception as e:
        print("❌ Erro inesperado ao criar pasta de saída:")
        print(str(e))
        exit(1)


def descobrir_arquivo_excel():
    """
    Tenta localizar automaticamente um .xlsx na mesma pasta do script.
    Se encontrar mais de um, pega o primeiro em ordem alfabética.
    Se não encontrar nenhum, gera erro amigável.
    """
    pasta_atual = os.path.dirname(os.path.abspath(__file__))
    candidatos = glob.glob(os.path.join(pasta_atual, "*.xlsx"))

    if not candidatos:
        raise FileNotFoundError(
            "❌ Nenhum arquivo .xlsx encontrado na mesma pasta do script.\n"
            "Coloque um Excel (ex: dados_exemplo.xlsx) aqui e rode de novo."
        )

    # Só pra log bonito:
    print("📄 Arquivo Excel detectado:", os.path.basename(candidatos[0]))
    return candidatos[0]


def carregar_dados(nome_arquivo: str) -> pd.DataFrame:
    """
    Lê o Excel e retorna um DataFrame padronizado.
    Requisitos:
    - Colunas: data, vendedor, valor
    """
    df = pd.read_excel(nome_arquivo)

    # normaliza nomes de colunas
    df.columns = [c.strip().lower() for c in df.columns]

    required_cols = {COL_DATA, COL_VENDEDOR, COL_VALOR}
    if not required_cols.issubset(df.columns):
        raise ValueError(
            f"Planilha precisa conter as colunas: {required_cols}. "
            f"Colunas encontradas: {df.columns.tolist()}"
        )

    # converter tipos
    df[COL_DATA] = pd.to_datetime(df[COL_DATA], dayfirst=True, errors="coerce")
    df[COL_VALOR] = pd.to_numeric(df[COL_VALOR], errors="coerce")

    # limpar linhas inválidas
    df = df.dropna(subset=[COL_DATA, COL_VALOR, COL_VENDEDOR])

    return df


def gerar_metricas(df: pd.DataFrame) -> dict:
    total = df[COL_VALOR].sum()
    media = df[COL_VALOR].mean()
    maximo = df[COL_VALOR].max()
    minimo = df[COL_VALOR].min()

    ranking = (
        df.groupby(COL_VENDEDOR)[COL_VALOR]
        .sum()
        .sort_values(ascending=False)
    )

    por_dia = (
        df.groupby(df[COL_DATA].dt.date)[COL_VALOR]
        .sum()
        .sort_index()
    )

    return {
        "total": float(total),
        "media": float(media),
        "maximo": float(maximo),
        "minimo": float(minimo),
        "ranking": ranking,
        "por_dia": por_dia,
    }


def salvar_grafico(por_dia: pd.Series, caminho_img: str):
    plt.figure()
    plt.plot(por_dia.index, por_dia.values, marker="o")
    plt.title("Evolução diária (valor total por dia)")
    plt.xlabel("Data")
    plt.ylabel("Valor total no dia")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(caminho_img)
    plt.close()


def gerar_relatorio_txt(metricas: dict, caminho_relatorio: str):
    agora = datetime.now().strftime("%d/%m/%Y %H:%M")

    linhas = []
    linhas.append("===== RELATÓRIO AUTOMÁTICO =====")
    linhas.append(f"Gerado em: {agora}")
    linhas.append("")
    linhas.append("Visão Geral:")
    linhas.append(f"- Total geral: R$ {metricas['total']:.2f}")
    linhas.append(f"- Média por registro: R$ {metricas['media']:.2f}")
    linhas.append(f"- Máximo registrado em uma linha: R$ {metricas['maximo']:.2f}")
    linhas.append(f"- Mínimo registrado em uma linha: R$ {metricas['minimo']:.2f}")
    linhas.append("")

    linhas.append("Top responsáveis (TOP 5):")
    top5 = metricas["ranking"].head(5)
    for nome, valor in top5.items():
        linhas.append(f"  - {nome}: R$ {valor:.2f}")
    linhas.append("")

    tendencia = metricas["por_dia"]
    if len(tendencia) >= 2:
        primeiro_dia_val = tendencia.iloc[0]
        ultimo_dia_val = tendencia.iloc[-1]
        diff = ultimo_dia_val - primeiro_dia_val
        if diff > 0:
            direcao = "aumento"
        elif diff < 0:
            direcao = "queda"
        else:
            direcao = "estável"

        linhas.append("Tendência recente:")
        linhas.append(f"- Primeiro dia registrado: R$ {primeiro_dia_val:.2f}")
        linhas.append(f"- Último dia registrado:   R$ {ultimo_dia_val:.2f}")
        linhas.append(f"- Variação geral: {direcao} de R$ {diff:.2f}")
    else:
        linhas.append("Tendência recente: dados insuficientes para análise.")
    linhas.append("")

    linhas.append("Gráfico gerado em:")
    linhas.append(f"- {caminho_relatorio.replace('relatorio_resumo.txt', 'grafico_vendas.png')}")
    linhas.append("")
    linhas.append("Relatório gerado automaticamente por Auto Report Bot 🐍")

    with open(caminho_relatorio, "w", encoding="utf-8") as f:
        f.write("\n".join(linhas))


def main():
    print(" Rodando Auto Report Bot...")

    # 1. Garantir pasta de saída
    garantir_pasta_saida()

    # 2. Descobrir e carregar o Excel automaticamente
    arquivo_excel = descobrir_arquivo_excel()
    df = carregar_dados(arquivo_excel)

    # 3. Métricas
    metricas = gerar_metricas(df)

    # 4. Gráfico
    salvar_grafico(metricas["por_dia"], ARQUIVO_GRAFICO)

    # 5. Relatório
    gerar_relatorio_txt(metricas, ARQUIVO_RELATORIO)

    print("✅ Relatório gerado com sucesso!")
    print(f"- KPIs e ranking -> {ARQUIVO_RELATORIO}")
    print(f"- Gráfico diário -> {ARQUIVO_GRAFICO}")
    print(f"- Pasta de saída -> {PASTA_SAIDA}")


if __name__ == "__main__":
    main()
