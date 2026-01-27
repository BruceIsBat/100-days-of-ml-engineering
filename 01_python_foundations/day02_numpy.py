import numpy as np
import pandas as pd
import time
import os
from typing import List

# Constants
FILENAME = "large_dataset.csv"

def load_data(filepath: str) -> pd.DataFrame:
    """Loads data from CSV. Handles generation if missing."""
    if not os.path.exists(filepath):
        print(f"⚠️ {filepath} not found. Generating data...")

        from day01_benchmark import generate_fake_data, NUM_ROWS
        generate_fake_data(filepath, NUM_ROWS)
    
    print(f"📂 Loading {filepath}...")
    return pd.read_csv(filepath)

def compute_with_loop(data: List[float]) -> float:
    """The 'Industrial' way: Manual iteration (Slow)."""
    total = 0.0
    count = 0
    for x in data:
        total += x
        count += 1
    return total / count if count else 0.0

def compute_with_numpy(data: np.ndarray) -> float:
    """The 'AI Engineering' way: Vectorization (Fast)."""
    return np.mean(data)

def benchmark():
    """Runs the battle between Loop and Vector."""
    

    df = load_data(FILENAME)
    print(f"📊 Dataset Size: {len(df):,} rows")
    print("-" * 40)


    py_list = df['amount'].tolist()
    start_time = time.time()
    result_py = compute_with_loop(py_list)
    time_py = time.time() - start_time
    print(f"1️⃣  Python Loop:\t{time_py:.6f} sec (Avg: {result_py:.2f})")


    np_array = df['amount'].to_numpy()
    start_time = time.time()
    result_np = compute_with_numpy(np_array)
    time_np = time.time() - start_time
    print(f"2️⃣  NumPy Vector:\t{time_np:.6f} sec (Avg: {result_np:.2f})")


    print("-" * 40)
    speedup = time_py / time_np
    print(f"🚀 ENGINEERING WIN: Vectorization is {speedup:.1f}x faster")

if __name__ == "__main__":
    benchmark()