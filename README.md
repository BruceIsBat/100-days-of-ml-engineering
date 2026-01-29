# 100 Days of ML Engineering: From Script to System 🚀

![Status](https://img.shields.io/badge/Status-Day%2004-green) 
![Focus](https://img.shields.io/badge/Focus-High%20Performance-orange)

> **The Mission:** Work that isn’t visible doesn't exist.

> **Motivation:** "You go explain tire, no evidence." 📉

> I am using `#100DaysOfAI` to document the evolution from "running notebooks" to **building scalable AI systems**. 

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
| **Tracking** | [MLflow](https://mlflow.org/) | Experiment tracking and model registry. |

---

## 🗺️ The Engineering Roadmap

### Phase 1: The Data Foundation (Days 1-20)
*Goal: Moving from slow loops to high-performance pipelines.*

| Day | Topic | Key Concepts & Learnings | Status |
| :--- | :--- | :--- | :--- |
| **00** | **The Reboot** | Defining the High-Performance Stack & Directory Setup. | ✅ Done |
| **01** | **Python Baseline** | Benchmarking raw Python loops to establish the "slow" baseline. Understanding RAM overhead (28 bytes/int). | ✅ Done |
| **02** | **Vectorization** | Replacing loops with **NumPy** broadcasting. Understanding **SIMD** and Contiguous Memory Layouts. | ✅ Done |
| **03** | **JIT Compilation** | Using **Numba** to compile Python functions to machine code (beating NumPy at its own game). | ✅ Done |
| **04** | **Memory Efficiency** | Using **Generators (yield)** to process infinite data with 0MB RAM (Lazy Evaluation). | ✅ Done |
| **05** | **The Polars Shift** | Implementing **Lazy Evaluation** to handle datasets larger than RAM. | ⏳ Upcoming |
| **10** | **Data Cleaning** | Building robust cleaning pipelines that don't crash in production. | ⏳ Upcoming |

**🎯 Phase 1 Deliverables:**
* A benchmark report comparing Python vs. NumPy vs. Polars speed.
* A reusable data processing pipeline capable of handling 1GB+ datasets on a laptop.

### Phase 2: Models as Software (Days 21-50)
*Goal: Treating ML models like software artifacts, not just scripts.*

* **Modular Training:** Refactoring notebook code into `src/train.py`.
* **Experiment Tracking:** Using **MLflow** to log metrics (Accuracy, F1, Latency).
* **Testing:** Writing **Pytest** units for data validation (e.g., checking for nulls before training).

**🎯 Phase 2 Deliverables:**
* A reproduceable training script.
* An MLflow dashboard with tracked experiments.

### Phase 3: Deployment & Ops (Days 51-75)
*Goal: "It works on my machine" -> "It works in the cloud".*

* **API Development:** Wrapping the model in a **FastAPI** endpoint.
* **Containerization:** Writing a multi-stage `Dockerfile` to minify the build.
* **CI/CD:** Setting up GitHub Actions to run tests automatically on push.

**🎯 Phase 3 Deliverables:**
* A live API endpoint serving predictions.
* A Docker container ready for cloud deployment.

### Phase 4: GenAI & RAG (Days 76-100)
*Goal: Orchestrating LLMs and Unstructured Data.*

* **Vector Search:** Storing embeddings in a vector database.
* **RAG Pipeline:** Retrieving context for LLMs to reduce hallucinations.
* **Agents:** Building tools that allow the LLM to query the SQL database.

**🎯 Phase 4 Deliverables:**
* A functional RAG Chatbot capable of answering questions from a custom document.

---

## 🏃‍♂️ How to Run

I use **[uv](https://github.com/astral-sh/uv)** for dependency management. 
*Why?* It is a Rust-based replacement for pip/poetry that is significantly faster and handles dependency resolution better.

```bash
# 1. Clone the repo
git clone [https://github.com/BruceIsBat/100-days-of-ml-engineering.git](https://github.com/BruceIsBat/100-days-of-ml-engineering.git)
cd 100-days-of-ml-engineering

# 2. Create Virtual Environment
python3 -m venv env
source env/bin/activate  # On Windows: env\Scripts\activate

# 3. Install Dependencies
pip install uv
uv pip install numpy pandas matplotlib psutil numba