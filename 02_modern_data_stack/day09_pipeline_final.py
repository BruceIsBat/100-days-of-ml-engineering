import polars as pl
import time

def production_pipeline(input_path):
    """
    Final Phase 1 Deliverable: 
    A reusable pipeline handling 1GB+ data with 0MB RAM pressure.
    """
    print(f"🚀 Executing Day 09 Final Pipeline on: {input_path}")
    start = time.perf_counter()
    
    # Using Lazy Scanning + Streaming for maximum efficiency
    q = (
        pl.scan_csv(input_path)
        .drop_nulls() 
        # Categorical casting saves massive memory on 'category' column
        .with_columns(pl.col("category").cast(pl.Categorical))
        .filter(pl.col("amount_a") > 15)
        .select([
            "category", 
            "amount_a", 
            (pl.col("amount_a") * 1.05).alias("taxed_amount")
        ])
    )
    
    # Final execution
    result = q.collect(streaming=True)
    
    duration = time.perf_counter() - start
    print(f"✅ Pipeline complete in {duration:.4f}s. Rows processed: {len(result):,}")
    return result

if __name__ == "__main__":
    # Pointing to the 30M row dataset you generated on Day 06
    df = production_pipeline("huge_dataset.csv")