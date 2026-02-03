# 100 Days of ML Engineering: From Script to System 🚀

![Status](https://img.shields.io/badge/Status-Day%2009-green) 
![Focus](https://img.shields.io/badge/Focus-High%20Performance-orange)

> **The Mission:** Work that isn’t visible doesn't exist.
> **Motivation:** "You go explain tire, no evidence." 📉

I am using `#100DaysOfML` to document the evolution from "running notebooks" to **building scalable AI systems**. 

This isn't just about training models; it's about **Engineering**: Latency, Memory Efficiency, API Design, and Deployment.

---

## 🛠️ The 2026 Tech Stack
I am moving beyond legacy tools to focus on the high-performance stack of the future.

| Category | Tool | Why? |
| :--- | :--- | :--- |
| **Data** | [Polars](https://pola.rs/) | Rust-based Lazy Evaluation (10-100x faster than Pandas). |
| **Core** | [NumPy](https://numpy.org/) | SIMD & Memory Layout Optimization. |
| **Serving** | [FastAPI](https://fastapi.tiangolo.com/) | Asynchronous, high-performance API serving. |
| **Ops** | [Docker](https://www.docker.com/) | Containerization (No more "it works on my machine"). |
| **Env** | [uv](https://github.com/astral-sh/uv) | Rust-based dependency management (10x faster than pip). |

---

## 🗺️ The Engineering Roadmap

### Phase 1: The Data Foundation (Days 1-20)
*Goal: Moving from slow loops to high-performance pipelines.*

| Day | Topic | Key Concepts & Learnings | Status |
| :--- | :--- | :--- | :--- |
| **00** | **The Reboot** | Defining the High-Performance Stack & Directory Setup. | ✅ Done |
| **01** | **Python Baseline** | Benchmarking raw loops vs Vectorization (Day 01). | ✅ Done |
| **02** | **Vectorization** | NumPy broadcasting and SIMD Memory Layouts. | ✅ Done |
| **03** | **JIT Compilation** | Using Numba to compile Python to machine code. | ✅ Done |
| **04** | **Memory Efficiency** | Using Generators (yield) for 0MB RAM pressure. | ✅ Done |
| **05** | **The Polars Shift** | Transitioning from Pandas to Rust-backed DataFrames. | ✅ Done |
| **06** | **Parquet & Benchmarks**| Comparing Pandas vs. Polars on 30M+ rows. | ✅ Done |
| **07** | **Streaming** | Using `streaming=True` for data larger than RAM. | ✅ Done |
| **08** | **Schema Control** | Strict typing and Categorical optimizations. | ✅ Done |
| **09** | **Final Pipeline** | Building a reusable, scalable ingestion engine. | ✅ Done |
| **10** | **Data Cleaning** | Building robust cleaning pipelines for production. | ⏳ Upcoming |

**🎯 Phase 1 Deliverables:**
* [x] Benchmark report: Polars vs. Pandas (Winner: Polars by ~250x on 30M rows).
* [x] Reusable data processing pipeline capable of handling 1GB+ datasets.

---

## 📉 The Evidence: Heavy Battle Results
From **Day 06**, here is the benchmark data that justifies the stack choice:
* **Dataset:** 30,000,000 Rows (~1.5 GB CSV)
* **Pandas:** ⏱️ ~12.4s (High Memory Pressure)
* **Polars (Lazy + Streaming):** ⏱️ **0.08s** (Minimal RAM footprint)



---

## 🏃‍♂️ How to Run

I use **[uv](https://github.com/astral-sh/uv)** for dependency management. 

```bash
# 1. Clone the repo
git clone [https://github.com/BruceIsBat/100-days-of-ml-engineering.git](https://github.com/BruceIsBat/100-days-of-ml-engineering.git)
cd 100-days-of-ml-engineering

# 2. Sync Environment
uv sync

# 3. Run the Day 09 Final Pipeline
python 02_modern_data_stack/day09_pipeline_final.py