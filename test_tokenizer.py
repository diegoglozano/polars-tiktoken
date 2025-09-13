#!/usr/bin/env python3

import polars as pl
import polars_tokenizer

# Create a simple test DataFrame
df = pl.DataFrame({
    "text": ["hello world", "test", "hello test world"]
})

print("Original DataFrame:")
print(df)

# Test the tokenizer
try:
    # Test pig latin function using the plugin
    df_pig = df.with_columns(
        polars_tokenizer.pig_latinnify(pl.col("text")).alias("pig_latin")
    )
    print("\nWith pig latin:")
    print(df_pig)
    
    # Test tokenizer using the plugin
    df_tokens = df.with_columns(
        polars_tokenizer.encode(pl.col("text")).alias("tokens")
    )
    print("\nWith tokens:")
    print(df_tokens)
    
    # Test using the namespace
    df_tokens_ns = df.with_columns(
        pl.col("text").tk.encode().alias("tokens_ns")
    )
    print("\nWith tokens (namespace):")
    print(df_tokens_ns)
    
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()