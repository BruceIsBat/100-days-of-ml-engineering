import pandas as pd
import polars as pl
import time
import os
import numpy as np
import gc

# Increase to 30 Million to force Memory Pressure
N_ROWS = 30_000_000 
FILENAME = "huge_dataset.csv"

def generate_heavy_data(filepath):
    print(f"🔨 Generating {N_ROWS:,} rows (approx 1-2 GB)...")
    # Categories for grouping
    categories = np.random.choice(['High', 'Medium', 'Low', 'Critical'], N_ROWS)
    # Two numeric columns to force multi-column processing
    amount_a = np.random.rand(N_ROWS) * 100
    amount_b = np.random.rand(N_ROWS) * 50
    
    df = pd.DataFrame({
        'category': categories, 
        'amount_a': amount_a,
        'amount_b': amount_b
    })
    df.to_csv(filepath, index=False)
    del df
    gc.collect() # Free up RAM immediately
    print("✅ Data generated.")

def benchmark():
    if not os.path.exists(FILENAME):
        generate_heavy_data(FILENAME)
    
    print(f"\n🚀 HEAVY BATTLE: Pandas vs. Polars ({N_ROWS:,} Rows)")
    print("-" * 50)

    # ---------------------------------------------------------
    # ROUND 1: PANDAS (The Memory Hog)
    # ---------------------------------------------------------
    print("1️⃣  Pandas (Standard)...")
    try:
        start = time.time()
        
        # Load (This might crash low-RAM laptops)
        df_pd = pd.read_csv(FILENAME)
        
        # Complex GroupBy (Multiple columns, multiple aggs)
        res_pd = (
            df_pd[df_pd['amount_a'] > 20]
            .groupby('category')
            .agg({
                'amount_a': ['mean', 'sum'],
                'amount_b': ['max']
            })
        )
        
        t_pd = time.time() - start
        print(f"   ⏱️  Pandas Time: {t_pd:.4f} s")
        del df_pd
        gc.collect()
        
    except MemoryError:
        print("   💥 Pandas CRASHED (Out of Memory)!")
        t_pd = 999.99 # Penalty time

    # ---------------------------------------------------------
    # ROUND 2: POLARS (The Streaming Engine)
    # ---------------------------------------------------------
    print("\n2️⃣  Polars (Lazy Stream)...")
    start = time.time()
    
    # Lazy Plan - No RAM spike
    q = (
        pl.scan_csv(FILENAME)
        .filter(pl.col("amount_a") > 20)
        .group_by("category")
        .agg([
            pl.col("amount_a").mean().alias("mean_a"),
            pl.col("amount_a").sum().alias("sum_a"),
            pl.col("amount_b").max().alias("max_b")
        ])
    )
    
    # Execute
    res_pl = q.collect()
    
    t_pl = time.time() - start
    print(f"   ⏱️  Polars Time: {t_pl:.4f} s")

    # ---------------------------------------------------------
    # VERDICT
    # ---------------------------------------------------------
    print("-" * 50)
    if t_pd == 999.99:
        print("🏆 WINNER: Polars (Because Pandas Died)")
    else:
        speedup = t_pd / t_pl
        print(f"🏆 WINNER: Polars is {speedup:.1f}x Faster")

if __name__ == "__main__":
    benchmark()