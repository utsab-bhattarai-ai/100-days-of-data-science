# 100 Days of Data Science 📊

My daily journey from **absolute beginner to advanced data scientist** — one lesson, one runnable script and one set of exercises every day.

## Roadmap

| Phase | Days | Focus |
|-------|------|-------|
| 1 | 1–15 | Python fundamentals |
| 2 | 16–23 | NumPy & numerical computing |
| 3 | 24–38 | Pandas & data wrangling |
| 4 | 39–45 | Data visualization |
| 5 | 46–56 | Statistics & probability |
| 6 | 57–61 | SQL for data science |
| 7 | 62–80 | Machine learning (scikit-learn) |
| 8 | 81–90 | Deep learning (PyTorch) |
| 9 | 91–100 | NLP, time series, deployment & capstone |

The full day-by-day plan is in [CURRICULUM.md](CURRICULUM.md), and what's done so far is in [PROGRESS.md](PROGRESS.md).

## How to study each day

1. Open `days/day-XXX-.../README.md` and read the lesson.
2. Run the demo: `python days/day-XXX-.../lesson.py`
3. Solve `exercises.py` yourself (replace the `TODO`s).
4. Only then compare with `solutions.py`.
5. Write one line about what you learned in [PROGRESS.md](PROGRESS.md).

## Setup

```bash
git clone https://github.com/utsab-bhattarai-ai/100-days-of-data-science.git
cd 100-days-of-data-science
python -m venv .venv
# Windows: .venv\Scripts\activate    macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

Phase 1 needs only plain Python 3.10+. Libraries in `requirements.txt` are needed from Phase 2 onward.
