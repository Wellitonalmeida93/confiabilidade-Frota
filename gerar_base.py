import os
import numpy as np
import pandas as pd


def gerar_bases(output_dir: str = ".") -> tuple[pd.DataFrame, pd.DataFrame]:
    """Gera bases sintéticas completas de Ativos da Frota e Ordens de Serviço (OS) para análise de confiabilidade."""
    rng = np.random.default_rng(42)

    ativos = [
        # placa, tipo_frota, modelo, ano, unidade, operacao, hodometro, km_mes_medio, receita_hora, valor_ativo
        ("ABC-4E21", "Cavalo 6x2", "Volvo FH 540", 2022, "Matriz Curitiba", "Rodoviário Longo", 319200, 11800, 210, 780000),
        ("RMC-8H19", "Cavalo 6x2", "Scania R 450", 2021, "Matriz Curitiba", "Rodoviário Longo", 419350, 11200, 205, 720000),
        ("PRX-2J04", "Cavalo 6x2", "Volvo FH 460", 2023, "Matriz Curitiba", "Rodoviário Longo", 198200, 12400, 215, 840000),
        ("CWB-7K33", "Cavalo 6x2", "DAF XF 530", 2022, "Filial Londrina", "Rodoviário Longo", 289500, 11500, 200, 760000),
        ("SJP-5M12", "Cavalo 6x2", "Scania R 500", 2020, "Matriz Curitiba", "Rodoviário Longo", 512300, 10600, 195, 650000),
        ("PGR-9N40", "Cavalo 6x2", "Mercedes Actros 2651", 2021, "Filial Ponta Grossa", "Rodoviário Longo", 387100, 10900, 198, 710000),
        ("LND-3P88", "Cavalo 6x2", "Volvo FH 540", 2023, "Filial Londrina", "Rodoviário Longo", 174600, 12100, 215, 850000),
        ("ARA-6Q15", "Cavalo 6x2", "Scania R 450", 2022, "Matriz Curitiba", "Rodoviário Longo", 299400, 11400, 205, 750000),
        ("CTB-1A90", "Cavalo 4x2", "Volvo FH 460", 2023, "Matriz Curitiba", "Transferência Sul", 164200, 9800, 175, 690000),
        ("CTB-2B74", "Cavalo 4x2", "Scania G 410", 2021, "Matriz Curitiba", "Transferência Sul", 342800, 9400, 170, 610000),
        ("SJP-4C62", "Cavalo 4x2", "Mercedes Actros 2045", 2022, "Filial Joinville", "Transferência Sul", 259150, 9600, 172, 640000),
        ("JVL-8D11", "Cavalo 4x2", "Volvo FM 380", 2020, "Filial Joinville", "Transferência Sul", 436100, 8900, 165, 560000),
        ("PGR-3F55", "Cavalo 4x2", "DAF CF 410", 2022, "Filial Ponta Grossa", "Transferência Sul", 261400, 9500, 170, 630000),
        ("LND-9G28", "Cavalo 4x2", "Scania G 410", 2023, "Filial Londrina", "Transferência Sul", 149300, 10100, 178, 700000),
        ("CAR-1021", "Carreta Sider", "Randon 3 Eixos", 2022, "Matriz Curitiba", "Implemento", 290000, 9200, 95, 240000),
        ("CAR-1044", "Carreta Baú", "Facchini 3 Eixos", 2021, "Matriz Curitiba", "Implemento", 355000, 8800, 90, 220000),
        ("CAR-1089", "Carreta Sider", "Randon 3 Eixos", 2023, "Filial Londrina", "Implemento", 172000, 9500, 95, 260000),
        ("CAR-1102", "Carreta Graneleira", "Librelato 3 Eixos", 2020, "Filial Ponta Grossa", "Implemento", 412000, 8400, 88, 210000),
        ("VUC-2101", "VUC / Toco", "VW Delivery 11.180", 2022, "Matriz Curitiba", "Distribuição RMC", 139300, 4800, 125, 360000),
        ("VUC-2108", "VUC / Toco", "Mercedes Accelo 1016", 2021, "Matriz Curitiba", "Distribuição RMC", 184900, 4500, 120, 330000),
        ("VUC-2115", "VUC / Toco", "Iveco Daily 70-170", 2023, "Filial Joinville", "Distribuição SC", 92300, 5100, 130, 380000),
        ("VUC-2122", "VUC / Toco", "VW Delivery 11.180", 2020, "Filial Londrina", "Distribuição Norte", 231700, 4300, 118, 295000),
    ]

    df_ativos = pd.DataFrame(
        ativos,
        columns=[
            "placa", "tipo_frota", "modelo", "ano_fabricacao", "unidade",
            "operacao", "hodometro_atual", "km_mes_medio", "receita_hora", "valor_ativo",
        ],
    )
    df_ativos["status_ativo"] = np.where(
        df_ativos["placa"].isin(["SJP-5M12", "VUC-2122"]), "Em Manutenção", "Ativo"
    )
    df_ativos["km_proxima_preventiva"] = ((df_ativos["hodometro_atual"] // 20000 + 1) * 20000)
    df_ativos["km_restante_preventiva"] = df_ativos["km_proxima_preventiva"] - df_ativos["hodometro_atual"]

    sistemas = [
        ("Freios & Pneumática", 0.22, 1650, 4.1, 6.0),
        ("Motor & Injeção", 0.17, 3450, 7.6, 10.0),
        ("Elétrica & Telemetria", 0.18, 980, 2.8, 4.0),
        ("Suspensão & Eixos", 0.16, 2150, 5.2, 8.0),
        ("Pneus & Rodagem", 0.15, 1920, 2.5, 4.0),
        ("Transmissão & Embreagem", 0.12, 2890, 6.6, 9.0),
    ]
    sis_nomes = [s[0] for s in sistemas]
    sis_probs = [s[1] for s in sistemas]
    sis_map = {s[0]: (s[2], s[3], s[4]) for s in sistemas}

    oficinas = [
        ("Oficina Interna Matriz", 0.48, 0.84, 0.88, 0.05),
        ("Concessionária Diesel PR", 0.22, 1.35, 1.08, 0.04),
        ("Auto Elétrica & Freios Sul", 0.18, 1.02, 0.96, 0.09),
        ("Rede Parceira Rodovia", 0.12, 1.28, 1.32, 0.14),
    ]
    of_nomes = [o[0] for o in oficinas]
    of_probs = [o[1] for o in oficinas]
    of_map = {o[0]: (o[2], o[3], o[4]) for o in oficinas}

    causas_corr = [
        "Desgaste Natural",
        "Atraso em Preventiva",
        "Falha Operacional",
        "Condição de Via / Rodovia",
        "Peça / Componente Defeituoso",
    ]
    causas_probs = [0.38, 0.24, 0.16, 0.12, 0.10]

    meses = pd.date_range("2026-01-01", "2026-12-01", freq="MS")
    meses_pt = {
        1: "Jan", 2: "Fev", 3: "Mar", 4: "Abr", 5: "Mai", 6: "Jun",
        7: "Jul", 8: "Ago", 9: "Set", 10: "Out", 11: "Nov", 12: "Dez"
    }

    registros_os = []
    os_counter = 1001

    for m_idx, mes_inicio in enumerate(meses):
        dias_mes = pd.Period(mes_inicio, freq="M").days_in_month
        prob_preventiva_base = min(0.76, 0.54 + m_idx * 0.019)

        for _, ativo in df_ativos.iterrows():
            idade = 2026 - ativo["ano_fabricacao"]
            lam = 1.65 + idade * 0.22
            if "Carreta" in ativo["tipo_frota"]:
                lam *= 0.68
            qtd_os = max(1 if rng.random() < 0.85 else 0, int(rng.poisson(lam)))

            for _ in range(qtd_os):
                dia = int(rng.integers(1, dias_mes + 1))
                hora = int(rng.integers(6, 20))
                data_abertura = mes_inicio + pd.Timedelta(days=dia - 1, hours=hora)

                tipo_os = "Preventiva" if rng.random() < prob_preventiva_base else "Corretiva"
                sistema = rng.choice(sis_nomes, p=sis_probs)
                oficina = rng.choice(of_nomes, p=of_probs)

                custo_base, tempo_base, sla_h = sis_map[sistema]
                mult_custo_of, mult_tempo_of, prob_retrab = of_map[oficina]

                if tipo_os == "Preventiva":
                    tempo_reparo = max(1.2, rng.normal(tempo_base * 0.65 * mult_tempo_of, 0.7))
                    custo_pecas = max(180.0, rng.normal(custo_base * 0.50 * mult_custo_of, custo_base * 0.14))
                    custo_mo = max(140.0, tempo_reparo * rng.uniform(115, 165))
                    criticidade = "Programada"
                    parada_nao_programada = False
                    causa_raiz = "Plano Preventivo"
                    retrabalho = bool(rng.random() < (prob_retrab * 0.35))
                else:
                    fator_melhoria = max(0.84, 1.08 - m_idx * 0.020)
                    tempo_reparo = max(1.8, rng.normal(tempo_base * 1.15 * mult_tempo_of * fator_melhoria, 1.3))
                    custo_pecas = max(320.0, rng.normal(custo_base * 1.18 * mult_custo_of, custo_base * 0.25))
                    custo_mo = max(210.0, tempo_reparo * rng.uniform(145, 210))
                    criticidade = "Alta" if tempo_reparo >= 6.5 else "Média"
                    parada_nao_programada = True
                    causa_raiz = str(rng.choice(causas_corr, p=causas_probs))
                    retrabalho = bool(rng.random() < prob_retrab)

                tempo_reparo = round(float(tempo_reparo), 1)
                custo_pecas = round(float(custo_pecas), 2)
                custo_mo = round(float(custo_mo), 2)
                custo_total = round(custo_pecas + custo_mo, 2)
                custo_parada = round(tempo_reparo * float(ativo["receita_hora"]), 2)
                dentro_sla = bool(tempo_reparo <= sla_h)
                data_fechamento = data_abertura + pd.Timedelta(hours=tempo_reparo)

                registros_os.append(
                    {
                        "os_id": f"OS-{os_counter}",
                        "data_abertura": data_abertura,
                        "data_fechamento": data_fechamento,
                        "ano_mes": mes_inicio.strftime("%Y-%m"),
                        "mes_label": f"{meses_pt[mes_inicio.month]}/26",
                        "placa": ativo["placa"],
                        "tipo_frota": ativo["tipo_frota"],
                        "modelo": ativo["modelo"],
                        "unidade": ativo["unidade"],
                        "tipo_os": tipo_os,
                        "sistema": sistema,
                        "causa_raiz": causa_raiz,
                        "oficina": oficina,
                        "criticidade": criticidade,
                        "parada_nao_programada": parada_nao_programada,
                        "retrabalho": retrabalho,
                        "sla_oficina_h": sla_h,
                        "dentro_sla": dentro_sla,
                        "horas_paradas": tempo_reparo,
                        "custo_pecas": custo_pecas,
                        "custo_mao_obra": custo_mo,
                        "custo_total": custo_total,
                        "custo_parada": custo_parada,
                    }
                )
                os_counter += 1

    df_os = pd.DataFrame(registros_os).sort_values("data_abertura").reset_index(drop=True)

    os.makedirs(output_dir, exist_ok=True)
    df_ativos.to_csv(os.path.join(output_dir, "ativos_frota.csv"), index=False)
    df_os.to_csv(os.path.join(output_dir, "ordens_servico.csv"), index=False)
    return df_ativos, df_os


if __name__ == "__main__":
    ativos, os_df = gerar_bases(".")
    print(f"Bases geradas: {len(ativos)} ativos | {len(os_df)} ordens de serviço")
