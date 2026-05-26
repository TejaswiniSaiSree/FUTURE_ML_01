import matplotlib.pyplot as plt

def sales_trend(df):

    plt.figure(
        figsize=(10,5)
    )

    plt.plot(
        df['Order Date'],
        df['Sales']
    )

    plt.title(
        "Monthly Sales Trend"
    )

    plt.xlabel("Date")

    plt.ylabel(
        "Sales"
    )

    plt.xticks(
        rotation=45
    )

    plt.savefig(
        "outputs/trend.png"
    )

    plt.show()