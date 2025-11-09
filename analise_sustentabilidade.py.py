import pandas as pd
import matplotlib.pyplot as plt

def carregar_dados(caminho_csv):
    """
    Carrega o arquivo CSV contendo os dados ambientais.
    """
    df = pd.read_csv(caminho_csv)
    return df


def limpar_dados(df):
    """
    Realiza limpeza básica dos dados:
    - Remove valores ausentes
    - Garante consistência dos tipos
    """
    df = df.dropna()
    return df


def calcular_estatisticas(df):
    """
    Calcula estatísticas descritivas considerando apenas colunas numéricas.
    """
    dados_numericos = df.select_dtypes(include=['float64', 'int64'])

    print("\n=== Estatísticas Gerais ===")
    print(dados_numericos.describe())

    print("\nMédias:")
    print(dados_numericos.mean())

    print("\nValores Máximos:")
    print(dados_numericos.max())

    print("\nValores Mínimos:")
    print(dados_numericos.min())



def gerar_graficos(df):
    """
    Gera e exibe gráficos dos indicadores ambientais.
    """

    # Qualidade do Ar
    plt.figure()
    plt.plot(df["mes"], df["qualidade_ar"])
    plt.title("Qualidade do Ar em São Paulo (6 meses)")
    plt.xlabel("Mês")
    plt.ylabel("Índice de Qualidade do Ar")
    plt.show()

    # Consumo de Energia
    plt.figure()
    plt.plot(df["mes"], df["consumo_energia"])
    plt.title("Consumo de Energia em São Paulo (6 meses)")
    plt.xlabel("Mês")
    plt.ylabel("Energia (MWh)")
    plt.show()

    # Resíduos Sólidos
    plt.figure()
    plt.plot(df["mes"], df["residuos_solidos"])
    plt.title("Resíduos Sólidos por Pessoa (6 meses)")
    plt.xlabel("Mês")
    plt.ylabel("Kg per capita/dia")
    plt.show()

    # Uso de Água
    plt.figure()
    plt.plot(df["mes"], df["uso_agua"])
    plt.title("Uso de Água por Pessoa (6 meses)")
    plt.xlabel("Mês")
    plt.ylabel("Litros por pessoa/dia")
    plt.show()

    # Comparativo
    plt.figure()
    plt.plot(df["mes"], df["consumo_energia"], label="Consumo de Energia")
    plt.plot(df["mes"], df["qualidade_ar"], label="Qualidade do Ar")
    plt.plot(df["mes"], df["residuos_solidos"], label="Resíduos Sólidos")
    plt.plot(df["mes"], df["uso_agua"], label="Uso de Água")
    plt.title("Comparação dos Indicadores Ambientais (São Paulo - 6 meses)")
    plt.xlabel("Mês")
    plt.ylabel("Valores")
    plt.legend()
    plt.show()


def main():
    print("Carregando dados...")
    df = carregar_dados("dados_sustentabilidade_sp_6meses.csv")

    print("Limpando dados...")
    df = limpar_dados(df)

    print("Calculando estatísticas...")
    calcular_estatisticas(df)

    print("Gerando gráficos...")
    gerar_graficos(df)

    print("\nAnálise concluída com sucesso!")


if __name__ == "__main__":
    main()

    
