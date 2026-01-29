import sys
import time
import psutil
import os


# UTILITIES (The Engineering Tools)

def get_memory_usage():
    """Returns current process memory usage in MB."""
    process = psutil.Process(os.getpid())
    return process.memory_info().rss / (1024 * 1024)

# METHOD 1: Eager Loading (The RAM Killer)

def eager_list(n):
    """Creates a massive list in memory at once."""
    print(f"   [Eager] Creating a list of {n:,} items...")
    # This forces Python to allocate memory for ALL numbers immediately
    return [i * i for i in range(n)]


# METHOD 2: Lazy Generation (The RAM Saver)

def lazy_generator(n):
    """Yields one item at a time. Zero memory storage."""
    print(f"   [Lazy]  Initializing generator for {n:,} items...")
    for i in range(n):
        yield i * i  # <--- The Magic Word


def run_benchmark():

    N = 10_000_000 
    
    print(f"🚀 MISSION: Process {N:,} records without crashing.\n")

    # --- ROUND 1: LIST ---
    print("1️⃣  Testing EAGER List (Standard Python)...")
    mem_before = get_memory_usage()
    start = time.time()
    
    try:
        my_list = eager_list(N) # <--- Allocates LOTS of RAM
        mem_after = get_memory_usage()
        list_time = time.time() - start
        
        print(f"   ⏱️  Time: {list_time:.4f} s")
        print(f"   💾 RAM Spike: {mem_after - mem_before:.2f} MB")
        
        # Cleanup to free ram for next test
        del my_list
        
    except MemoryError:
        print("   💥 CRASH: Not enough RAM!")

    print("-" * 40)

    # --- ROUND 2: GENERATOR ---
    print("2️⃣  Testing LAZY Generator (The Engineering Way)...")
    mem_before = get_memory_usage()
    start = time.time()
    
    my_gen = lazy_generator(N) # <--- Allocates ALMOST NOTHING
    
    # We consume the generator to prove we actually did the work
    # (We sum it so we don't store it)
    total = sum(my_gen)
    
    mem_after = get_memory_usage()
    gen_time = time.time() - start
    
    print(f"   ⏱️  Time: {gen_time:.4f} s")
    print(f"   💾 RAM Spike: {mem_after - mem_before:.2f} MB")
    
    print("-" * 40)
    print("📊 THE VERDICT")
    print(f"   Eager List RAM:  High (Hundreds of MB)")
    print(f"   Lazy Gen RAM:    {mem_after - mem_before:.2f} MB (Practically Zero)")

if __name__ == "__main__":
    run_benchmark()