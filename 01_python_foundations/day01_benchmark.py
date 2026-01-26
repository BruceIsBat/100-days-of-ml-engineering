import time
import os
import random


NUM_ROWS = 1_000_000


def generate_fake_data(filename: str, num_rows: int) -> None:
    """Generate a CSV file with fake data for benchmarking."""
    
    print(f"Generating {num_rows} rows of fake data in {filename}...")
    with open(filename, 'w') as f:
        f.write("transaction_id,amount,category\n")
        for i in range(num_rows):
            f.write(f"{i},{random.uniform(1000, 100_000_000):.2f},{random.choice(['A', 'B', 'C'])}\n")
    print("Data generation complete.")


def process_data_pythonic(filename: str) -> None:
    """Process the file and compute total amount per category in a pythonic way."""

    print("\n--- Starting Pure Python Processing ---\n")
    start_time = time.time()

    total_amount = 0
    count = 0

    with open(filename, 'r') as f:
        next(f)  # Skip header
        for line in f:
            parts = line.strip().split(',')
            total_amount += float(parts[1])
            count += 1

    avg = total_amount / count if count > 0 else 0
    end_time = time.time()

    print(f"Result: Average Transaction = ${avg:.2f}")
    print(f"Pure Python Processing Time: {end_time - start_time:.4f} seconds")  


if __name__ == "__main__":
    filename = "large_dataset.csv"

    if not os.path.exists(filename):
        generate_fake_data(filename, NUM_ROWS)

    process_data_pythonic(filename)