#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


def load_mean_and_final(filename):
    """
    Wczytuje plik CSV i zwraca:
    - games: liczba rozegranych gier
    - generations: pokolenia
    - mean_score: średnia z 32 uruchomień w %
    - final_values: wyniki końcowe w %
    """
    df = pd.read_csv(filename, sep=",")
    games = df.iloc[:, 1]
    generations = df.iloc[:, 0]
    runs = df.iloc[:, 3:]  # kolumny z wynikami
    mean_score = runs.mean(axis=1) * 100
    final_values = runs.iloc[-1] * 100
    return games, generations, mean_score, final_values


def main():
    files = ["1ers.csv", "1crs.csv", "2crs.csv", "1c.csv", "2c.csv"]
    labels = ["1-Evol-RS", "1-Coev-RS", "2-Coev-RS", "1-Coev", "2-Coev"]

    color_map = {"1-Coev": "black", "1-Coev-RS": "green", "1-Evol-RS": "blue",
                 "2-Coev": "magenta", "2-Coev-RS": "red"}
    marker_map = {"1-Coev": 's', "1-Coev-RS": '^', "1-Evol-RS": 'o',
                  "2-Coev": 'd', "2-Coev-RS": 'D'}

    # ===== 1️⃣ WYKRES PRZEBIEGÓW =====
    fig = plt.figure(figsize=(10, 8))
    ax_main = fig.add_subplot(1, 2, 1)
    final_for_boxplot = []

    # pobierz dane pierwszego pliku, aby ustawić zakresy
    first_games, first_gens, _, _ = load_mean_and_final(files[0])[0:4]
    games_k = np.array(first_games) / 1000.0

    for file, label in zip(files, labels):
        games, generations, mean_score, final_values = load_mean_and_final(file)
        ax_main.plot(games / 1000.0, mean_score,
                     label=label,
                     color=color_map[label],
                     marker=marker_map[label],
                     markevery=25,
                     markeredgecolor='black',
                     linewidth=1.2)
        final_for_boxplot.append(final_values)

    ax_main.set_xlim(0, games_k.max())
    ax_main.set_ylim(60, 100)
    ax_main.set_xlabel(r"Rozegranych gier ($\times 1000$)")
    ax_main.set_ylabel("Odsetek wygranych gier [%]")
    ax_main.set_title("Przebieg algorytmów (średnia z 32 uruchomień)")
    ax_main.grid(True, linestyle=':', color='grey', dashes=(2, 4))
    ax_main.legend()

    # górna oś: pokolenia
    ax_top = ax_main.twiny()
    ax_top.set_xlim(ax_main.get_xlim())
    ticks_games = np.linspace(games_k.min(), games_k.max(), 6)


    # Górna oś pokoleń – co 40 od 0 do najbliższej pełnej wartości większej od max pokolenia
    gen_step = 40
    gen_max = int(np.ceil(first_gens.max() / gen_step) * gen_step)
    gen_ticks = np.arange(0, gen_max + 1, gen_step)
    ax_top.set_xticks(ticks_games)
    ax_top.set_xticklabels(gen_ticks)
    ax_top.set_xlabel("Pokolenie")
    ax_top.tick_params(direction="in")

    # ===== 2️⃣ BOXPLOT KOŃCOWY =====
    ax_box = fig.add_subplot(1, 2, 2)
    order = ["1-Evol-RS", "1-Coev-RS", "2-Coev-RS", "1-Coev", "2-Coev"]
    box_data = [final_for_boxplot[labels.index(lbl)] for lbl in order]

    ax_box.boxplot(box_data,
                   tick_labels=order,
                   showmeans=True,
                   notch=True,
                   sym="+",
                   medianprops=dict(color="red", linewidth=1.5),
                   whiskerprops=dict(color="blue", linestyle="--", linewidth=1.5, dashes=(7, 6)),
                   boxprops=dict(color="blue", linewidth=1.5),
                   flierprops=dict(markeredgecolor="blue"),
                   capprops=dict(linewidth=1.5),
                   meanprops=dict(marker="o", markersize=6, markeredgecolor="black", markerfacecolor="blue"))

    ax_box.grid(True, linestyle=':', dashes=(2, 4))
    ax_box.set_ylim(60, 100)
    ax_box.tick_params(direction="in", top=True)
    ax_box.tick_params(axis='y', labelright=True, labelleft=False, left=False, right=True)

    for tick in ax_box.get_xticklabels():
        tick.set_rotation(20)

    plt.tight_layout()
    plt.savefig("Plot.pdf")
    plt.show()
    plt.close()


if __name__ == "__main__":
    main()
