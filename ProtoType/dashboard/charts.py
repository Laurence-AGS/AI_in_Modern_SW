import plotly.express as px

def coverage_bar(df, x="run", y="coverage.coverage_percent"):
    if df.empty or y not in df.columns:
        return None
    fig = px.bar(df, x=x, y=y, color="model", title="Coverage per Run")
    return fig

def pass_fail_stack(df):
    if df.empty:
        return None
    if "passed" not in df.columns or "failed" not in df.columns:
        return None
    fig = px.bar(df, x="run", y=["passed", "failed"], title="Passed vs Failed Tests", barmode="stack")
    return fig
