import polars as pl
import polars_tokenizer
from polars_tokenizer import pig_latinnify


df = pl.DataFrame(
    {
        "english": ["this", "is", "not", "pig", "latin"],
    }
)
result = (
    df
    .with_columns(
        pig_latinnify("english")
        .alias("pig_latin_1"),
        pl.col("english").tk.encode().alias("pig_latin_2"),
    )
)
print(result)
