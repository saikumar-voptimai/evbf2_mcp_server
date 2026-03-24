"""
MCP tools for generating safe, executable Plotly Python code.

Design contract:
  - These tools return a CODE STRING, not a rendered figure.
  - The code assumes a pandas DataFrame named `df` exists in the execution scope.
  - The caller (Streamlit app) executes: exec(code, {"df": df, "go": go, "px": px})
  - All generated code is validated by sanitizer.validate_plot_code() before returning.
  - Column names are injected as string literals into the code — no user input reaches exec().
"""

import textwrap

from evonith_mcp.utils.sanitizer import validate_plot_code


def _safe_str(s: str) -> str:
    """Escape a string for safe embedding in generated code as a literal."""
    return s.replace("\\", "\\\\").replace('"', '\\"').replace("'", "\\'")


def _checked(code: str) -> dict:
    """Run the safety check and return the result dict or raise."""
    valid, msg = validate_plot_code(code)
    if not valid:
        raise ValueError(f"Safety check failed: {msg}")
    return {
        "code": code,
        "execution_note": (
            "Execute with: exec(result['code'], {'df': your_dataframe}). "
            "The variable `fig` will be available after execution."
        ),
    }


def generate_trend_plot(
    x_col: str,
    y_cols: list[str],
    title: str,
    y_axis_label: str = "Value",
    x_axis_label: str = "Time",
) -> dict:
    """
    Generate Plotly code for a multi-line time-series trend chart.

    Args:
        x_col:        Column to use as the X axis (typically "time").
        y_cols:       One or more column names to plot as separate lines.
        title:        Chart title.
        y_axis_label: Y axis label.
        x_axis_label: X axis label.

    Returns dict with "code" (str) ready to exec with a `df` variable.
    """
    traces = "\n    ".join(
        f'go.Scatter(x=df["{_safe_str(col)}"], y=df["{_safe_str(col)}"], '
        f'mode="lines", name="{_safe_str(col)}"),'
        for col in y_cols
    )
    code = textwrap.dedent(f"""\
        import plotly.graph_objects as go

        fig = go.Figure(data=[
            {traces}
        ])
        fig.update_layout(
            title="{_safe_str(title)}",
            xaxis_title="{_safe_str(x_axis_label)}",
            yaxis_title="{_safe_str(y_axis_label)}",
            hovermode="x unified",
            template="plotly_white",
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        )
    """)
    return _checked(code)


def generate_profile_plot(
    x_col: str,
    y_col: str,
    title: str,
    x_axis_label: str = "Level / Zone",
    y_axis_label: str = "Value",
    orientation: str = "v",
) -> dict:
    """
    Generate Plotly code for a furnace profile chart (value vs height/zone).

    Args:
        x_col:        Column for the horizontal axis (e.g. furnace level).
        y_col:        Column for the value axis (e.g. temperature).
        title:        Chart title.
        x_axis_label: X axis label.
        y_axis_label: Y axis label.
        orientation:  "v" for vertical bars, "h" for horizontal.
    """
    code = textwrap.dedent(f"""\
        import plotly.graph_objects as go

        fig = go.Figure(data=[
            go.Bar(
                x=df["{_safe_str(x_col)}"],
                y=df["{_safe_str(y_col)}"],
                orientation="{orientation}",
                marker_color="steelblue",
            )
        ])
        fig.update_layout(
            title="{_safe_str(title)}",
            xaxis_title="{_safe_str(x_axis_label)}",
            yaxis_title="{_safe_str(y_axis_label)}",
            template="plotly_white",
        )
    """)
    return _checked(code)


def generate_correlation_scatter(
    x_col: str,
    y_col: str,
    title: str,
    color_col: str | None = None,
    x_axis_label: str | None = None,
    y_axis_label: str | None = None,
    trendline: bool = True,
) -> dict:
    """
    Generate Plotly code for a scatter plot to explore correlations.

    Args:
        x_col:        Column for X axis.
        y_col:        Column for Y axis.
        title:        Chart title.
        color_col:    Optional column to color-code points (e.g. material_type, shift).
        x_axis_label: X axis label (defaults to x_col).
        y_axis_label: Y axis label (defaults to y_col).
        trendline:    If True, adds an OLS trendline using plotly.express.
    """
    x_label = _safe_str(x_axis_label or x_col)
    y_label = _safe_str(y_axis_label or y_col)

    if trendline:
        color_arg = f'color=df["{_safe_str(color_col)}"],' if color_col else ""
        code = textwrap.dedent(f"""\
            import plotly.express as px

            fig = px.scatter(
                df,
                x="{_safe_str(x_col)}",
                y="{_safe_str(y_col)}",
                {color_arg}
                trendline="ols",
                title="{_safe_str(title)}",
                labels={{"{_safe_str(x_col)}": "{x_label}", "{_safe_str(y_col)}": "{y_label}"}},
                template="plotly_white",
            )
        """)
    else:
        color_arg = f', marker=dict(color=df["{_safe_str(color_col)}"])' if color_col else ""
        code = textwrap.dedent(f"""\
            import plotly.graph_objects as go

            fig = go.Figure(data=[
                go.Scatter(
                    x=df["{_safe_str(x_col)}"],
                    y=df["{_safe_str(y_col)}"],
                    mode="markers"{color_arg},
                )
            ])
            fig.update_layout(
                title="{_safe_str(title)}",
                xaxis_title="{x_label}",
                yaxis_title="{y_label}",
                template="plotly_white",
            )
        """)
    return _checked(code)


def generate_shift_comparison(
    value_col: str,
    group_col: str,
    title: str,
    chart_type: str = "box",
    y_axis_label: str | None = None,
) -> dict:
    """
    Generate Plotly code for comparing a KPI across shifts, days, or material types.

    Args:
        value_col:   Column containing the numeric KPI.
        group_col:   Column to group by (e.g. "shift", "date", "material_type").
        title:       Chart title.
        chart_type:  "box" for box-and-whisker, "bar" for bar chart (mean values).
        y_axis_label: Y axis label (defaults to value_col).
    """
    y_label = _safe_str(y_axis_label or value_col)

    if chart_type == "box":
        code = textwrap.dedent(f"""\
            import plotly.express as px

            fig = px.box(
                df,
                x="{_safe_str(group_col)}",
                y="{_safe_str(value_col)}",
                title="{_safe_str(title)}",
                labels={{"{_safe_str(value_col)}": "{y_label}"}},
                template="plotly_white",
            )
        """)
    else:
        # Bar chart of mean values per group
        code = textwrap.dedent(f"""\
            import plotly.express as px

            _agg = df.groupby("{_safe_str(group_col)}")["{_safe_str(value_col)}"].mean().reset_index()
            fig = px.bar(
                _agg,
                x="{_safe_str(group_col)}",
                y="{_safe_str(value_col)}",
                title="{_safe_str(title)}",
                labels={{"{_safe_str(value_col)}": "{y_label}"}},
                template="plotly_white",
            )
        """)
    return _checked(code)
