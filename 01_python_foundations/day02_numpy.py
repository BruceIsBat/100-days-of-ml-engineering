import numpy as np
import time
import pandas as pd
import os


def process_data_numpy(filename: str) -> None:
    """Process the file and compute total amount per category using NumPy."""

    print("\n--- Starting NumPy Processing ---\n")
    start_time = time.time()

    df = pd.read_csv(filename)
    amounts = df['amount'].to_numpy()

    avg = np.mean(amounts)
    end_time = time.time()
    print(f"Result: Average Transaction = ${avg:.2f}")
    print(f"NumPy Processing Time: {end_time - start_time:.4f} seconds")


if __name__ == "__main__":
    filename = "large_dataset.csv"

    if not os.path.exists(filename):
        from day01_benchmark import generate_fake_data, NUM_ROWS
        generate_fake_data(filename, NUM_ROWS)
    process_data_numpy(filename)
