# 100 Days of ML Engineering: From Script to System 🚀

![Status](https://img.shields.io/badge/Status-Day%2001-green) 
![Focus](https://img.shields.io/badge/Focus-High%20Performance-orange)

> **The Mission:** Work that isn’t visible doesn't exist.

> **Motivation:** "You go explain tire, no evidence." 📉

> I am using `#100DaysOfAI` to document the evolution from "running notebooks" to **building scalable AI systems**. 

This isn't just about training models; it's about **Engineering**: Latency, Memory Efficiency (Polars), API Design, and Deployment.

## 🛠️ The 2026 Tech Stack
I am moving beyond legacy tools to focus on the high-performance stack of the future:
* **Data:** `Polars` (Rust-based speed) over standard Pandas.
* **Core:** `NumPy` & `Vectorization` (Memory Layout Optimization).
* **Serving:** `FastAPI` & `Docker` (No "it works on my machine").
* **Tracking:** `MLflow` & `DVC` (Data Version Control).

---

## 🗺️ The Engineering Roadmap

### Phase 1: The Data Foundation (Days 1-20)
*Goal: Moving from slow loops to high-performance pipelines.*
| Day | Topic | Engineering Concept | Status |
| :--- | :--- | :--- | :--- |
| **00** | The Reboot | Defining the High-Performance Stack | ✅ Done |
| **01** | Python Baseline | Benchmarking Loops vs. Iterator Pattern | ✅ Done |
| **02** | Vectorization | SIMD & Memory Layouts (NumPy) | ⏳ Upcoming |
| **05** | The Polars Shift | Lazy Evaluation vs. Eager Execution | ⏳ Upcoming |

### Phase 2: Models as Software (Days 21-50)
*Goal: Treating ML models like software artifacts.*
* Building Training Pipelines (not just cells).
* Experiment Tracking (MLflow).
* Unit Testing for Data (Pytest).

### Phase 3: Deployment & Ops (Days 51-75)
*Goal: "It works on my machine" -> "It works in the cloud".*
* Wrapping models in **FastAPI**.
* **Dockerizing** the inference engine.
* CI/CD for ML.

### Phase 4: GenAI & RAG (Days 76-100)
*Goal: Orchestrating LLMs.*
* Vector Databases & Embeddings.
* Building a RAG (Retrieval Augmented Generation) System.
* Agents & Tool Usage.

---

## 🏃‍♂️ How to Run

I use **`uv`** for blazing fast dependency management.

```bash
# 1. Clone the repo
git clone [https://github.com/BruceIsBat/100-days-of-ml-engineering.git](https://github.com/BruceIsBat/100-days-of-ml-engineering.git)
cd 100-days-of-ml-engineering

# 2. Create Virtual Environment
python3 -m venv env
source env/bin/activate

# 3. Install Dependencies
pip install uv
uv pip install numpy pandas matplotlib