import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ---------- LOAD AND CLEAN DATA ----------

def load_data():
    df = pd.read_csv("fcc-forum-pageviews.csv", parse_dates=["date"])
    df = df.set_index("date")
    return df


def clean_data(df):
    lower = df["value"].quantile(0.025)
    upper = df["value"].quantile(0.975)

    df = df[(df["value"] >= lower) & (df["value"] <= upper)]
    return df


# ---------- DRAW LINE PLOT ----------

def draw_line_plot():

    df = load_data()
    df = clean_data(df)

    plt.figure(figsize=(14, 6))
    plt.plot(df.index, df["value"])

    plt.title("Daily freeCodeCamp Forum Page Views 5/2016-12/2019")
    plt.xlabel("Date")
    plt.ylabel("Page Views")

    fig = plt.gcf()
    fig.savefig("line_plot.png")

    return fig


# ---------- DRAW BAR PLOT ----------

def draw_bar_plot():

    df = load_data()
    df = clean_data(df).copy()

    # Prepare data
    df["year"] = df.index.year
    df["month"] = df.index.month_name()

    # Pivot table for average views
    df_bar = df.groupby(["year", "month"])["value"].mean().unstack()

    # Reorder months
    month_order = [
        "January", "February", "March", "April",
        "May", "June", "July", "August",
        "September", "October", "November", "December"
    ]

    df_bar = df_bar[month_order]

    # Draw plot
    df_bar.plot(kind="bar")

    plt.xlabel("Years")
    plt.ylabel("Average Page Views")
    plt.legend(title="Months")

    fig = plt.gcf()
    fig.savefig("bar_plot.png")

    return fig


# ---------- DRAW BOX PLOT ----------

def draw_box_plot():

    df = load_data()
    df = clean_data(df).copy()

    # Prepare data for box plots
    df["year"] = df.index.year
    df["month"] = df.index.month
    df["month_name"] = df.index.month_name()

    # Create figure
    plt.figure(figsize=(12, 6))

    # Year-wise box plot
    plt.subplot(1, 2, 1)
    sns.boxplot(data=df, x="year", y="value")
    plt.title("Year-wise Box Plot (Trend)")
    plt.xlabel("Year")
    plt.ylabel("Page Views")

    # Month-wise box plot
    plt.subplot(1, 2, 2)
    sns.boxplot(data=df, x="month_name", y="value",
                order=[
                    "January", "February", "March", "April",
                    "May", "June", "July", "August",
                    "September", "October", "November", "December"
                ])

    plt.title("Month-wise Box Plot (Seasonality)")
    plt.xlabel("Month")
    plt.ylabel("Page Views")

    fig = plt.gcf()
    fig.savefig("box_plot.png")

    return fig
