import pandas as pd
from .base_viz import BaseViz


class DashboardBuilder:

    def __init__(self, df: pd.DataFrame):
        self.df = df

    # -------------------------------------------------------------
    # 1. Revenue trend over time
    # -------------------------------------------------------------
    def revenue_trend(self):
        df = self.df.copy()
        df["date"] = pd.to_datetime(df["date"])
        daily = df.groupby("date")["total_price"].sum().reset_index()

        fig = BaseViz.plot_line(
            daily,
            x="date",
            y="total_price",
            title="Revenue Trend Over Time"
        )
        return fig

    # -------------------------------------------------------------
    # 2. Product category distribution (pie)
    # -------------------------------------------------------------
    def category_distribution(self):
        df = self.df.copy()
        category = df.groupby("product_category")["total_price"].sum().reset_index()

        fig = BaseViz.plot_pie(
            category,
            names="product_category",
            values="total_price",
            title="Revenue by Product Category"
        )
        return fig

    # -------------------------------------------------------------
    # 3. Payment method breakdown
    # -------------------------------------------------------------
    def payment_method_distribution(self):
        df = self.df.copy()
        pay = df.groupby("payment_method")["total_price"].sum().reset_index()

        fig = BaseViz.plot_bar(
            pay,
            x="payment_method",
            y="total_price",
            title="Payment Method Breakdown"
        )
        return fig

    # -------------------------------------------------------------
    # 4. Store performance (bar chart)
    # -------------------------------------------------------------
    def store_performance(self):
        df = self.df.copy()
        store = df.groupby("store_id")["total_price"].sum().reset_index()

        fig = BaseViz.plot_bar(
            store,
            x="store_id",
            y="total_price",
            title="Store Performance (Total Revenue)"
        )
        return fig

    # -------------------------------------------------------------
    # 5. Scatter: quantity vs. total price
    # -------------------------------------------------------------
    def quantity_price_scatter(self):
        df = self.df.copy()

        fig = BaseViz.plot_scatter(
            df,
            x="quantity",
            y="total_price",
            size="quantity",
            color="product_category",
            title="Quantity vs Total Price (Colored by Category)"
        )
        return fig

    # -------------------------------------------------------------
    # 6. Full dashboard with 4 panels
    # -------------------------------------------------------------
    def full_dashboard(self):
        fig1 = self.revenue_trend()
        fig2 = self.category_distribution()
        fig3 = self.payment_method_distribution()
        fig4 = self.store_performance()

        # return subplots as single figure
        composed = BaseViz.plot_subplots(
            [fig1, fig2, fig3, fig4],
            rows=2, cols=2,
            subplot_titles=[
                "Revenue Trend",
                "Category Revenue",
                "Payment Methods",
                "Store Revenue"
            ]
        )
        return composed
