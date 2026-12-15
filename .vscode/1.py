
import sys
import time
import traceback

import numpy as np
import pandas as pd

# ----------------------------- PARÂMETROS ---------------------------------

ATIVOS = {
    "EUR/USD": "EURUSD=X",
    "GBP/USD": "GBPUSD=X",
    "USD/JPY": "USDJPY=X",
    "USD/BRL": "USDBRL=X",
    "Bitcoin": "BTC-USD",
    "Ethereum": "ETH-USD",
    "Ouro": "GC=F",
    "Prata": "SI=F",
}

INICIO = "2018-01-01"

CAPITAL_INICIAL = 10_000.0
RISCO_POR_TRADE = 0.01

MULT_STOP = 2.0
MULT_ALVO = 3.0

CUSTO = 0.0005

EMA_RAPIDA = 50
EMA_LENTA = 200

RSI_PER = 14
ATR_PER = 14

RSI_COMPRA = 40
RSI_VENDA = 60


# ----------------------------- INDICADORES --------------------------------

def rsi(close, n=14):
    delta = close.diff()

    ganho = delta.clip(lower=0)
    perda = -delta.clip(upper=0)

    media_ganho = ganho.ewm(
        alpha=1 / n,
        adjust=False,
        min_periods=n
    ).mean()

    media_perda = perda.ewm(
        alpha=1 / n,
        adjust=False,
        min_periods=n
    ).mean()

    rs = media_ganho / media_perda.replace(0, np.nan)

    resultado = 100 - (100 / (1 + rs))

    resultado = resultado.mask(
        (media_perda == 0) & (media_ganho > 0), 100
    )

    resultado = resultado.mask(
        (media_perda == 0) & (media_ganho == 0), 50
    )

    return resultado


def atr(df, n=14):
    tr = pd.concat(
        [
            df["High"] - df["Low"],
            (df["High"] - df["Close"].shift()).abs(),
            (df["Low"] - df["Close"].shift()).abs(),
        ],
        axis=1
    ).max(axis=1)

    return tr.ewm(
        alpha=1 / n,
        adjust=False,
        min_periods=n
    ).mean()


def preparar(df):
    df = df.copy()

    df = df.sort_index()
    df = df[~df.index.duplicated(keep="last")]

    df["ema_r"] = df["Close"].ewm(
        span=EMA_RAPIDA,
        adjust=False
    ).mean()

    df["ema_l"] = df["Close"].ewm(
        span=EMA_LENTA,
        adjust=False
    ).mean()

    df["rsi"] = rsi(df["Close"], RSI_PER)
    df["atr"] = atr(df, ATR_PER)

    return df.replace([np.inf, -np.inf], np.nan).dropna()


# ----------------------------- DADOS --------------------------------------

def baixar(ticker, tentativas=3):

    try:
        import yfinance as yf
    except ImportError:
        raise RuntimeError(
            "Instale as dependências: "
            "pip install yfinance pandas numpy"
        )

    ultimo_erro = "Erro desconhecido"

    for tentativa in range(1, tentativas + 1):

        try:
            df = yf.download(
                ticker,
                start=INICIO,
                auto_adjust=True,
                progress=False,
                threads=False
            )

            if df is None or df.empty:
                df = yf.Ticker(ticker).history(
                    start=INICIO,
                    auto_adjust=True
                )

            if df is None or df.empty:
                raise ValueError("Nenhum dado retornado pelo Yahoo Finance.")

            if isinstance(df.columns, pd.MultiIndex):
                df.columns = df.columns.get_level_values(0)

            df = df.loc[:, ~df.columns.duplicated()]

            colunas = ["Open", "High", "Low", "Close"]

            faltam = [
                coluna for coluna in colunas
                if coluna not in df.columns
            ]

            if faltam:
                raise ValueError(
                    f"Colunas ausentes: {faltam}"
                )

            df = df[colunas].copy()

            df = df.apply(pd.to_numeric, errors="coerce")
            df = df.dropna()

            if df.empty:
                raise ValueError("Dados inválidos após limpeza.")

            return df

        except Exception as e:
            ultimo_erro = f"{type(e).__name__}: {e}"

            print(
                f"Tentativa {tentativa}/{tentativas} "
                f"falhou para {ticker}: {ultimo_erro}"
            )

            if tentativa < tentativas:
                time.sleep(2 * tentativa)

    raise RuntimeError(ultimo_erro)


# ----------------------------- DADOS SINTÉTICOS ---------------------------

def dados_sinteticos(seed):

    rng = np.random.default_rng(seed)

    n = 2000

    ret = rng.normal(0.0003, 0.015, n)

    close = 100 * np.exp(np.cumsum(ret))

    open_ = np.r_[close[0], close[:-1]]

    high = np.maximum(open_, close) * (
        1 + rng.uniform(0, 0.01, n)
    )

    low = np.minimum(open_, close) * (
        1 - rng.uniform(0, 0.01, n)
    )

    idx = pd.date_range(
        "2018-01-01",
        periods=n,
        freq="D"
    )

    return pd.DataFrame(
        {
            "Open": open_,
            "High": high,
            "Low": low,
            "Close": close
        },
        index=idx
    )


# ----------------------------- BACKTEST -----------------------------------

def backtest(df):

    o = df["Open"].to_numpy()
    h = df["High"].to_numpy()
    l = df["Low"].to_numpy()
    c = df["Close"].to_numpy()

    ema_r = df["ema_r"].to_numpy()
    ema_l = df["ema_l"].to_numpy()

    rsi_ = df["rsi"].to_numpy()
    atr_ = df["atr"].to_numpy()

    capital = CAPITAL_INICIAL

    pos = None
    sinal = 0

    trades = []
    curva = [capital]

    def fechar_posicao(preco_saida):

        nonlocal capital, pos

        d = pos["dir"]

        bruto = (
            d
            * (preco_saida - pos["entrada"])
            * pos["qtd"]
        )

        custos = CUSTO * (
            pos["entrada"] + preco_saida
        ) * pos["qtd"]

        resultado = bruto - custos

        capital += resultado

        trades.append(resultado)

        pos = None

    for i in range(1, len(df)):

        # 1. Entrada na abertura do candle seguinte

        if pos is None and sinal != 0:

            d = sinal

            entrada = o[i]

            dist = MULT_STOP * atr_[i - 1]

            if (
                np.isfinite(dist)
                and dist > 0
                and entrada > 0
                and capital > 0
            ):

                risco_monetario = capital * RISCO_POR_TRADE

                # Considera custo estimado de entrada e saída
                risco_unitario = dist + CUSTO * (
                    entrada + entrada + dist
                )

                qtd_risco = risco_monetario / risco_unitario

                qtd_capital = capital / (
                    entrada * (1 + CUSTO)
                )

                qtd = min(qtd_risco, qtd_capital)

                if qtd > 0 and np.isfinite(qtd):

                    pos = {
                        "dir": d,
                        "entrada": entrada,
                        "stop": entrada - d * dist,
                        "alvo": entrada + d * MULT_ALVO * atr_[i - 1],
                        "qtd": qtd
                    }

        sinal = 0

        # 2. Gerenciamento da posição

        if pos is not None:

            d = pos["dir"]

            if d == 1:

                bateu_stop = l[i] <= pos["stop"]
                bateu_alvo = h[i] >= pos["alvo"]

                if o[i] <= pos["stop"]:
                    saida = o[i]
                elif bateu_stop:
                    saida = pos["stop"]
                elif o[i] >= pos["alvo"]:
                    saida = o[i]
                elif bateu_alvo:
                    saida = pos["alvo"]
                else:
                    saida = None

            else:

                bateu_stop = h[i] >= pos["stop"]
                bateu_alvo = l[i] <= pos["alvo"]

                if o[i] >= pos["stop"]:
                    saida = o[i]
                elif bateu_stop:
                    saida = pos["stop"]
                elif o[i] <= pos["alvo"]:
                    saida = o[i]
                elif bateu_alvo:
                    saida = pos["alvo"]
                else:
                    saida = None

            if saida is not None:
                fechar_posicao(saida)

        # 3. Geração de sinais no fechamento

        if pos is None and i < len(df) - 1:

            tendencia_alta = ema_r[i] > ema_l[i]
            tendencia_baixa = ema_r[i] < ema_l[i]

            cruzou_compra = (
                rsi_[i - 1] < RSI_COMPRA
                and rsi_[i] >= RSI_COMPRA
            )

            cruzou_venda = (
                rsi_[i - 1] > RSI_VENDA
                and rsi_[i] <= RSI_VENDA
            )

            if tendencia_alta and cruzou_compra:
                sinal = 1

            elif tendencia_baixa and cruzou_venda:
                sinal = -1

        # 4. Patrimônio marcado a mercado

        aberto = 0.0

        if pos is not None:

            aberto = (
                pos["dir"]
                * (c[i] - pos["entrada"])
                * pos["qtd"]
            )

        curva.append(capital + aberto)

    # 5. Encerramento da posição no último fechamento

    if pos is not None:

        fechar_posicao(c[-1])

        curva[-1] = capital

    return np.array(trades), np.array(curva)


# ----------------------------- MÉTRICAS -----------------------------------

def metricas(nome, df, trades, curva):

    retorno = curva[-1] / CAPITAL_INICIAL - 1

    pico = np.maximum.accumulate(curva)

    max_dd = np.min(
        (curva - pico) / np.maximum(pico, 1e-12)
    )

    ganhos = trades[trades > 0].sum()

    perdas = -trades[trades < 0].sum()

    fator = (
        ganhos / perdas
        if perdas > 0
        else float("inf") if ganhos > 0
        else 0.0
    )

    acerto = (
        (trades > 0).mean()
        if len(trades)
        else 0.0
    )

    buy_hold = (
        df["Close"].iloc[-1]
        / df["Close"].iloc[0]
        - 1
    )

    return {
        "Ativo": nome,
        "Trades": len(trades),
        "Acerto": f"{acerto:.1%}",
        "Fator lucro": f"{fator:.2f}",
        "Retorno": f"{retorno:+.2%}",
        "Max DD": f"{max_dd:.2%}",
        "Buy & Hold": f"{buy_hold:+.2%}"
    }


# ----------------------------- PRINCIPAL ----------------------------------

def main():

    teste = "--teste" in sys.argv
    debug = "--debug" in sys.argv

    linhas = []
    falhas = []

    for k, (nome, ticker) in enumerate(ATIVOS.items()):

        print(f"\nAnalisando {nome} ({ticker})...")

        try:

            df = (
                dados_sinteticos(k)
                if teste
                else baixar(ticker)
            )

            df = preparar(df)

            if len(df) < 250:

                raise ValueError(
                    f"Poucos dados: {len(df)} candles."
                )

            trades, curva = backtest(df)

            resultado = metricas(
                nome,
                df,
                trades,
                curva
            )

            linhas.append(resultado)

        except Exception as e:

            falhas.append(
                f"- {nome} ({ticker}): {e}"
            )

            if debug:
                traceback.print_exc()

    if linhas:

        resultado_df = pd.DataFrame(linhas)

        print("\n" + "=" * 75)
        print("RESULTADO DO BACKTEST")
        print("=" * 75)

        print(
            resultado_df.to_string(index=False)
        )

    if falhas:

        print("\nATIVOS COM ERRO:")

        print("\n".join(falhas))

        print("\nExecute com --debug para detalhes.")

    if teste:

        print(
            "\nMODO TESTE: dados sintéticos. "
            "Resultados sem significado financeiro."
        )


if __name__ == "__main__":
    main()
