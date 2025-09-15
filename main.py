import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("dataset_faker.csv")

def mean_time_by_age(df):

    bins = range(15, 66, 5)
    labels = [f"{i}-{i+4}" for i in bins[:-1]]
    df["RangoEdad"] = pd.cut(df["Edad"], bins=bins, labels=labels, right=False)

    mean_time = df.groupby("RangoEdad")["Tiempo Promedio en Redes Sociales"].mean()

    bar_color = "#0F4C81"
    edge_color = "#2C3E50"
    grid_color = "#BDC3C7"

    plt.figure(figsize=(12,6))
    mean_time.plot(kind="bar", color=bar_color, edgecolor=edge_color)
    plt.title("Mean time in social networks by age range (5 years)", fontsize=16, fontweight="bold", color=edge_color)
    plt.xlabel("Age Range", fontsize=12, fontweight="bold", color=edge_color)
    plt.ylabel("Mean time in social networks (hours)", fontsize=12, fontweight="bold", color=edge_color)
    plt.xticks(rotation=45, fontsize=10, color=edge_color)
    plt.yticks(color=edge_color)
    plt.grid(axis="y", alpha=0.5, color=grid_color, linestyle="--")
    plt.tight_layout()
    plt.show()

import matplotlib.pyplot as plt

def boxplot_time_by_social(df):
    """
    Generates a boxplot showing the distribution of social media time
    according to favorite social network.

    Parameter:
    df (pandas.DataFrame): Dataset with columns
                           "Tiempo Promedio en Redes Sociales" and "Red Social Favorita".
    """
    plt.figure(figsize=(10,6))
    df.boxplot(
        column="Tiempo Promedio en Redes Sociales",
        by="Red Social Favorita",
        grid=False,
        patch_artist=True,
        boxprops=dict(facecolor="#0F4C81", color="black"),
        medianprops=dict(color="red", linewidth=2),
        whiskerprops=dict(color="black"),
        capprops=dict(color="black"),
        flierprops=dict(marker="o", color="gray", alpha=0.5)
    )

    plt.title("Distribution of social media time by favorite network", fontsize=14, fontweight="bold")
    plt.suptitle("")  # Remove automatic pandas title
    plt.xlabel("Favorite Social Network", fontsize=12, fontweight="bold")
    plt.ylabel("Time in Social Networks (hours)", fontsize=12, fontweight="bold")
    plt.grid(axis="y", linestyle="--", alpha=0.5)
    plt.show()

def users_by_specialization(df):

    counts = df["Area de especialización"].value_counts()

    plt.figure(figsize=(10,6))
    counts.plot(kind="bar", color="#0F4C81", edgecolor="#2C3E50")
    plt.title("Number of users by area of specialization", fontsize=14, fontweight="bold")
    plt.xlabel("Area of Specialization", fontsize=12, fontweight="bold")
    plt.ylabel("Number of Users", fontsize=12, fontweight="bold")
    plt.xticks(rotation=45, fontsize=10)
    plt.yticks(fontsize=10)
    plt.grid(axis="y", linestyle="--", alpha=0.5)
    plt.tight_layout()
    plt.show()


# mean_time_by_age(df)
# boxplot_time_by_social(df)
# users_by_specialization(df)

age_mean = df["Edad"].mean()
age_median = df["Edad"].median()
age_mode = df["Edad"].mode()[0]

print(f"Mean Age: {age_mean:.2f}")
print(f"Median Age: {age_median}")
print(f"Mode Age: {age_mode}")
