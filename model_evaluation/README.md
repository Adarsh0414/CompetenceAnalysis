# Model Evaluation - GPT-J for Student Competence Analysis

## Setup Instructions

1. Create and activate a Python virtual environment:

```bash
python -m venv venv
source venv/bin/activate # Linux/macOS
venv\Scripts\activate # Windows
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

## Running the Evaluation

- Place sample student Python code snippets in `sample_inputs/`.
- Run the evaluation script to generate prompts:

```bash
python evaluate_gptj.py
```

- Use `evaluation_metrics.py` to analyze the outputs.

## Dependencies

- transformers
- torch
- sentence-transformers

Refer to `requirements.txt` for full details.

---

