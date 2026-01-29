import numpy as np
import pandas as pd
import time
import os
from numba import njit

# Constants
FILENAME = "large_dataset.csv"

def load_data(filepath: str) -> np.ndarray:
    """Loads data. Generates if missing."""
    if not os.path.exists(filepath):
        print(f"⚠️ {filepath} not found. Generating data...")
        from day01_benchmark import generate_fake_data, NUM_ROWS
        generate_fake_data(filepath, NUM_ROWS)
    
    print(f"📂 Loading {filepath}...")
    df = pd.read_csv(filepath)
    return df['amount'].to_numpy()

# CONTENDER 1: Pure Python Loop (The Snail)

def loop_python(data):
    total = 0.0
    for x in data:
        if x > 50:  # Conditional Logic
            total += x
    return total

# CONTENDER 2: NumPy Vectorization (The Standard)

def vector_numpy(data):
    # NumPy creates a temporary boolean array here (Memory Overhead)
    return np.sum(data[data > 50])

# CONTENDER 3: Numba JIT (The Cheat Code)

# <--- This decorator compiles the function to Machine Code
@njit  
def jit_numba(data):
    total = 0.0
    for x in data:
        if x > 50:
            total += x
    return total

def benchmark():
    data = load_data(FILENAME)
    print(f"📊 Dataset: {len(data):,} rows (int64)")
    print("-" * 50)

    # 1. Python Loop
    start = time.time()
    res_py = loop_python(data)
    t_py = time.time() - start
    print(f"1️⃣  Python Loop:\t{t_py:.6f} s")

    # 2. NumPy
    start = time.time()
    res_np = vector_numpy(data)
    t_np = time.time() - start
    print(f"2️⃣  NumPy Vector:\t{t_np:.6f} s")

    # 3. Numba 
    start = time.time()
    res_jit = jit_numba(data)
    t_jit_compile = time.time() - start
    print(f"3️⃣  Numba (Cold):\t{t_jit_compile:.6f} s (Compiling...)")

    # 4. Numba
    start = time.time()
    res_jit = jit_numba(data)
    t_jit_hot = time.time() - start
    print(f"4️⃣  Numba (Hot):\t{t_jit_hot:.6f} s (Machine Code)")

    print("-" * 50)
    print(f"🚀 Speedup (Numba vs Python): {t_py / t_jit_hot:.1f}x")
    print(f"🔥 Speedup (Numba vs NumPy):  {t_np / t_jit_hot:.1f}x")

if __name__ == "__main__":
    benchmark()