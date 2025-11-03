import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress


def draw_plot():
    # 1️⃣ Import data
    df = pd.read_csv("epa-sea-level.csv")

    # 2️⃣ Create scatter plot
    plt.figure(figsize=(10, 6))
    plt.scatter(df["Year"], df["CSIRO Adjusted Sea Level"], color='steelblue', label='Data')

    # 3️⃣ Create first line of best fit (using all data)
    res_all = linregress(df["Year"], df["CSIRO Adjusted Sea Level"])
    x_all = pd.Series(range(1880, 2051))
    y_all = res_all.intercept + res_all.slope * x_all
    plt.plot(x_all, y_all, 'r', label='Best fit (1880–2050)')

    # 4️⃣ Create second line of best fit (from year 2000 onwards)
    df_recent = df[df["Year"] >= 2000]
    res_recent = linregress(df_recent["Year"], df_recent["CSIRO Adjusted Sea Level"])
    x_recent = pd.Series(range(2000, 2051))
    y_recent = res_recent.intercept + res_recent.slope * x_recent
    plt.plot(x_recent, y_recent, 'green', label='Best fit (2000–2050)')

    # 5️⃣ Add labels, title, legend, and grid
    plt.title("Rise in Sea Level")
    plt.xlabel("Year")
    plt.ylabel("Sea Level (inches)")
    plt.legend()
    plt.grid(True)

    # 6️⃣ Save plot and return figure
    plt.savefig("sea_level_plot.png")
    return plt.gca()
