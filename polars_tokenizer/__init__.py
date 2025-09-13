from __future__ import annotations

from pathlib import Path
from typing import TYPE_CHECKING

import polars as pl
from polars.plugins import register_plugin_function

from polars_tokenizer._internal import __version__ as __version__

if TYPE_CHECKING:
    from polars_tokenizer.typing import IntoExprColumn

LIB = Path(__file__).parent


@pl.api.register_expr_namespace("tk")
class Tokenizer:
    def __init__(self, expr: pl.Expr) -> None:
        self._expr = expr

    def encode(self) -> pl.Expr:
        return register_plugin_function(
            args=[self._expr],
            plugin_path=LIB,
            function_name="encode",
            is_elementwise=True,
        )

def pig_latinnify(expr: IntoExprColumn) -> pl.Expr:
    return register_plugin_function(
        args=[expr],
        plugin_path=LIB,
        function_name="pig_latinnify",
        is_elementwise=True,
    )

def encode(expr: IntoExprColumn) -> pl.Expr:
    return register_plugin_function(
        args=[expr],
        plugin_path=LIB,
        function_name="encode",
        is_elementwise=True,
    )
