import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd


class BaseViz:
    @staticmethod
    def plot_scatter(df: pd.DataFrame, x: str, y: str, size: str, color: str, title: str) -> go.Figure:
        fig = px.scatter(df, x=x, y=y, size=size, color=color, title=title)
        return fig

    @staticmethod
    def plot_line(df: pd.DataFrame, x: str, y: str, title: str) -> go.Figure:
        fig = px.line(df, x=x, y=y, title=title)
        return fig

    @staticmethod
    def plot_bar(df: pd.DataFrame, x: str, y: str, title: str) -> go.Figure:
        fig = px.bar(df, x=x, y=y, title=title)
        return fig

    @staticmethod
    def plot_subplots(figures: list, rows: int, cols: int, subplot_titles: list) -> go.Figure:
        fig = make_subplots(rows=rows, cols=cols, subplot_titles=subplot_titles)
        for i, subplot in enumerate(figures):
            row = (i // cols) + 1
            col = (i % cols) + 1
            for trace in subplot.data:
                fig.add_trace(trace, row=row, col=col)
        return fig

    @staticmethod   
    def plot_histogram(df: pd.DataFrame, x: str, title: str) -> go.Figure:
        fig = px.histogram(df, x=x, title=title)
        return fig

    @staticmethod
    def plot_pie(df: pd.DataFrame, names: str, values: str, title: str) -> go.Figure:
        fig = px.pie(df, names=names, values=values, title=title)
        return fig