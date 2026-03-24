"""Unit tests for the plot code safety checker — no InfluxDB required."""

import pytest

from evonith_mcp.utils.sanitizer import validate_plot_code


class TestAllowedCode:

    def test_plotly_express(self):
        code = "import plotly.express as px\nfig = px.line(df, x='time', y='value')"
        valid, msg = validate_plot_code(code)
        assert valid, msg

    def test_plotly_graph_objects(self):
        code = (
            "import plotly.graph_objects as go\n"
            "fig = go.Figure(data=[go.Scatter(x=df['time'], y=df['value'])])\n"
        )
        valid, msg = validate_plot_code(code)
        assert valid, msg

    def test_pandas_import(self):
        code = "import pandas as pd\nimport plotly.express as px\nfig = px.line(df)"
        valid, msg = validate_plot_code(code)
        assert valid, msg

    def test_numpy_import(self):
        code = "import numpy as np\nimport plotly.express as px\nfig = px.scatter(df)"
        valid, msg = validate_plot_code(code)
        assert valid, msg

    def test_from_plotly_import(self):
        code = "from plotly import graph_objects as go\nfig = go.Figure()"
        valid, msg = validate_plot_code(code)
        assert valid, msg

    def test_complex_valid_code(self):
        code = (
            "import plotly.graph_objects as go\n"
            "import pandas as pd\n"
            "_agg = df.groupby('shift')['coke_rate'].mean().reset_index()\n"
            "fig = go.Figure(data=[go.Bar(x=_agg['shift'], y=_agg['coke_rate'])])\n"
            "fig.update_layout(title='Coke Rate by Shift', template='plotly_white')\n"
        )
        valid, msg = validate_plot_code(code)
        assert valid, msg


class TestForbiddenImports:

    def test_os_import(self):
        code = "import os\nfig = None"
        valid, _ = validate_plot_code(code)
        assert not valid

    def test_subprocess_import(self):
        code = "import subprocess\nfig = None"
        valid, _ = validate_plot_code(code)
        assert not valid

    def test_sys_import(self):
        code = "import sys\nfig = None"
        valid, _ = validate_plot_code(code)
        assert not valid

    def test_requests_import(self):
        code = "import requests\nfig = None"
        valid, _ = validate_plot_code(code)
        assert not valid

    def test_from_os_import(self):
        code = "from os import path\nfig = None"
        valid, _ = validate_plot_code(code)
        assert not valid

    def test_pathlib_import(self):
        code = "from pathlib import Path\nfig = None"
        valid, _ = validate_plot_code(code)
        assert not valid


class TestForbiddenCalls:

    def test_exec_call(self):
        code = "exec('import os')\nfig = None"
        valid, _ = validate_plot_code(code)
        assert not valid

    def test_eval_call(self):
        code = "x = eval('1+1')\nfig = None"
        valid, _ = validate_plot_code(code)
        assert not valid

    def test_open_call(self):
        code = "f = open('/etc/passwd')\nfig = None"
        valid, _ = validate_plot_code(code)
        assert not valid

    def test_compile_call(self):
        code = "compile('import os', '', 'exec')\nfig = None"
        valid, _ = validate_plot_code(code)
        assert not valid


class TestEdgeCases:

    def test_syntax_error(self):
        code = "this is not valid python !!!"
        valid, msg = validate_plot_code(code)
        assert not valid
        assert "Syntax error" in msg

    def test_empty_code(self):
        valid, _ = validate_plot_code("")
        assert valid
