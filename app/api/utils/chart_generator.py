import base64
from io import BytesIO
from typing import Any

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns


def _fig_to_base64(fig: plt.Figure) -> str:
    buffer = BytesIO()
    fig.savefig(buffer, format="png", dpi=140, bbox_inches="tight")
    plt.close(fig)
    buffer.seek(0)
    return base64.b64encode(buffer.read()).decode("utf-8")


def gerar_heatmap_falhas(dados_heatmap: list[dict[str, Any]]) -> str:
    dias = [
        "Monday",
        "Tuesday",
        "Wednesday",
        "Thursday",
        "Friday",
        "Saturday",
        "Sunday",
    ]
    horas = sorted({int(item["hora"]) for item in dados_heatmap})

    matriz = np.zeros((len(dias), len(horas)))
    dia_idx = {dia: idx for idx, dia in enumerate(dias)}
    hora_idx = {hora: idx for idx, hora in enumerate(horas)}

    for item in dados_heatmap:
        d = str(item.get("dia", "Monday"))
        h = int(item.get("hora", 0))
        v = float(item.get("ocorrencias", 0))
        if d in dia_idx and h in hora_idx:
            matriz[dia_idx[d], hora_idx[h]] = v

    fig, ax = plt.subplots(figsize=(9, 3.4))
    sns.heatmap(
        matriz,
        cmap="YlOrRd",
        linewidths=0.5,
        cbar=True,
        xticklabels=horas,
        yticklabels=dias,
        ax=ax,
    )
    ax.set_title("Heatmap de Falhas por Dia e Hora", fontsize=12, weight="bold")
    ax.set_xlabel("Hora")
    ax.set_ylabel("Dia da Semana")
    fig.tight_layout()

    return _fig_to_base64(fig)


def gerar_matriz_risco(dados_risco: list[dict[str, Any]]) -> str:
    fig, ax = plt.subplots(figsize=(7.4, 4.2))

    x = [float(item.get("frequencia", 0)) for item in dados_risco]
    y = [
        float(item.get("duracao", item.get("duracao_media", 0))) for item in dados_risco
    ]
    s = [
        max(80, float(item.get("count", item.get("perda_total", 1))) * 0.6)
        for item in dados_risco
    ]
    labels = [str(item.get("label", item.get("descricao", ""))) for item in dados_risco]

    scatter = ax.scatter(
        x, y, s=s, c=y, cmap="YlOrRd", alpha=0.8, edgecolors="white", linewidths=1
    )

    for idx, label in enumerate(labels):
        ax.annotate(
            label,
            (x[idx], y[idx]),
            textcoords="offset points",
            xytext=(5, 5),
            fontsize=8,
        )

    plt.colorbar(scatter, ax=ax, label="Duracao")
    ax.set_title("Matriz de Risco (Frequencia x Duracao)", fontsize=12, weight="bold")
    ax.set_xlabel("Frequencia")
    ax.set_ylabel("Duracao (h)")
    ax.grid(True, alpha=0.25)
    fig.tight_layout()

    return _fig_to_base64(fig)


def gerar_gantt_chart(tasks: list[dict[str, Any]]) -> str:
    fig, ax = plt.subplots(figsize=(9.5, 3.8))

    color_map = {
        "critical": "#b5123b",
        "high": "#e16b2c",
        "medium": "#f0c240",
        "low": "#2ca58d",
    }

    for idx, task in enumerate(tasks):
        start = np.datetime64(str(task.get("startDate", "2026-01-01")))
        end = np.datetime64(str(task.get("endDate", "2026-01-02")))
        duration = max(1, int((end - start) / np.timedelta64(1, "D")))
        severity = str(task.get("severity", "low")).lower()
        color = color_map.get(severity, "#2ca58d")

        ax.barh(
            y=idx,
            width=duration,
            left=start.astype("datetime64[D]").astype("int"),
            color=color,
            edgecolor="white",
            height=0.55,
        )

    ax.set_yticks(range(len(tasks)))
    ax.set_yticklabels(
        [str(task.get("name", f"Task {idx + 1}")) for idx, task in enumerate(tasks)]
    )
    ax.set_title("Timeline de Ocorrencias", fontsize=12, weight="bold")
    ax.set_xlabel("Linha do tempo (dias)")
    ax.grid(axis="x", alpha=0.2)
    fig.tight_layout()

    return _fig_to_base64(fig)


def gerar_mapa_ativos(points: list[dict[str, Any]], title: str) -> str:
    fig, ax = plt.subplots(figsize=(8.8, 4.0))
    ax.set_facecolor("#f3f5f6")

    xs = [float(item.get("lon", 0)) for item in points]
    ys = [float(item.get("lat", 0)) for item in points]
    labels = [str(item.get("name", "")) for item in points]

    ax.scatter(xs, ys, s=55, c="#1da1f2", edgecolors="white", linewidths=0.8)

    for idx, label in enumerate(labels):
        if idx % 2 == 0:
            ax.annotate(
                label,
                (xs[idx], ys[idx]),
                fontsize=7,
                xytext=(4, 3),
                textcoords="offset points",
            )

    ax.set_title(title, fontsize=12, weight="bold")
    ax.set_xlabel("Longitude")
    ax.set_ylabel("Latitude")
    ax.grid(alpha=0.18)
    fig.tight_layout()

    return _fig_to_base64(fig)


def gerar_ranking_complexo(labels: list[str], values: list[float], title: str) -> str:
    fig, ax = plt.subplots(figsize=(8.8, 4.0))

    palette = [
        "#f2d23c",
        "#efc33a",
        "#f0b04f",
        "#e77a52",
        "#d65f79",
        "#b14ba0",
        "#8137ad",
        "#5d2aa6",
        "#34309f",
    ]
    bars = ax.bar(
        labels, values, color=palette[: len(labels)], edgecolor="white", linewidth=0.7
    )

    for bar, val in zip(bars, values):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            val + 0.7,
            f"{val:.2f}",
            ha="center",
            va="bottom",
            fontsize=8,
        )

    ax.set_title(title, fontsize=12, weight="bold")
    ax.set_ylabel("Health Score Medio (%)")
    ax.set_ylim(0, max(values) * 1.15 if values else 100)
    ax.grid(axis="y", alpha=0.2)
    fig.tight_layout()

    return _fig_to_base64(fig)


def gerar_qualidade_projeto(projects: list[dict[str, Any]], title: str) -> str:
    fig, ax = plt.subplots(figsize=(8.8, 4.0))

    labels = [str(item.get("projeto", "")) for item in projects]
    values = [float(item.get("score", 0)) for item in projects]
    x = np.arange(len(labels))

    bars = ax.bar(x, values, color="#25a36f", edgecolor="white", linewidth=0.7)
    for bar, val in zip(bars, values):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            val + 1.0,
            f"{val:.1f}",
            ha="center",
            va="bottom",
            fontsize=8,
        )

    ax.set_xticks(x)
    ax.set_xticklabels(labels, rotation=0, fontsize=8)
    ax.set_ylim(0, 100)
    ax.set_ylabel("Qualidade (%)")
    ax.set_title(title, fontsize=12, weight="bold")
    ax.grid(axis="y", alpha=0.2)
    fig.tight_layout()

    return _fig_to_base64(fig)


def gerar_curtailment_projeto(
    labels: list[str], values: list[float], title: str
) -> str:
    fig, ax = plt.subplots(figsize=(8.8, 4.0))

    y = np.arange(len(labels))
    colors = ["#f7e49d", "#f3d87a", "#edc95a", "#e8b84a", "#d9763a", "#b5163b"]
    picked = [colors[min(idx, len(colors) - 1)] for idx in range(len(labels))]

    bars = ax.barh(y, values, color=picked, edgecolor="white", linewidth=0.7)
    for bar, val in zip(bars, values):
        ax.text(
            val + 0.2,
            bar.get_y() + bar.get_height() / 2,
            f"{val:.2f}",
            va="center",
            fontsize=8,
        )

    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=8)
    ax.invert_yaxis()
    ax.set_xlabel("Curtailment (%)")
    ax.set_title(title, fontsize=12, weight="bold")
    ax.grid(axis="x", alpha=0.2)
    fig.tight_layout()

    return _fig_to_base64(fig)


def gerar_heatmap_corrente_strings(
    strings_labels: list[str], horas: list[int], matriz_corrente: list[list[float]]
) -> str:
    fig, ax = plt.subplots(figsize=(11.8, 3.2))

    sns.heatmap(
        np.array(matriz_corrente),
        cmap="viridis",
        linewidths=0.15,
        cbar=True,
        xticklabels=horas,
        yticklabels=strings_labels,
        ax=ax,
    )

    ax.set_title(
        "Perfil de Corrente por String (Media Mensal)", fontsize=12, weight="bold"
    )
    ax.set_xlabel("Hora do Dia")
    ax.set_ylabel("String")
    fig.tight_layout()

    return _fig_to_base64(fig)


def gerar_boxplot_desvio_strings(
    strings_labels: list[str], desvios_por_string: list[list[float]]
) -> str:
    fig, ax = plt.subplots(figsize=(11.8, 3.4))

    bp = ax.boxplot(
        desvios_por_string,
        labels=strings_labels,
        patch_artist=True,
        showfliers=False,
    )

    palette = [
        "#818cf8",
        "#fb7185",
        "#34d399",
        "#c084fc",
        "#fdba74",
        "#22d3ee",
        "#f472b6",
        "#a3e635",
    ]

    for patch, color in zip(bp["boxes"], palette):
        patch.set_facecolor(color)
        patch.set_alpha(0.4)

    ax.axhline(0, color="#6b7280", linestyle="--", linewidth=1)
    ax.set_title(
        "Dispersao de Desvios Relativos por String", fontsize=12, weight="bold"
    )
    ax.set_ylabel("Desvio Relativo (%)")
    ax.set_xlabel("String")
    ax.grid(axis="y", alpha=0.2)
    fig.tight_layout()

    return _fig_to_base64(fig)
