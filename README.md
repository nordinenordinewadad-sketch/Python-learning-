# Python Learning

A structured, hands-on path from Python fundamentals to data science, machine learning, and AI engineering.

## Learning roadmap

1. **Python fundamentals** — variables, types, input/output, conditions, loops, functions, modules, exceptions, and files.
2. **Data structures and algorithms** — lists, tuples, dictionaries, sets, searching, sorting, recursion, and complexity.
3. **Object-oriented programming** — classes, objects, inheritance, composition, and clean code.
4. **Data analysis** — NumPy, Pandas, visualization with Matplotlib, and exploratory data analysis.
5. **Machine learning** — scikit-learn, preprocessing, regression, classification, evaluation, and model selection.
6. **Deep learning and AI engineering** — PyTorch, neural networks, APIs, LLM applications, testing, and deployment.

## Repository layout

```text
.
├── lessons/          # Notes and worked examples, organized by topic
├── exercises/        # Small exercises with increasing difficulty
├── projects/         # End-to-end portfolio projects
├── src/python_learning/
├── tests/            # Automated checks
├── requirements.txt
└── pyproject.toml
```

## Setup (Windows PowerShell)

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If PowerShell blocks activation, use the environment directly:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## Run checks

```powershell
python -m pytest
```

## Working principles

- Learn one concept, then implement it without copying.
- Keep exercises small and commit progress regularly.
- Write readable code and test edge cases.
- Never commit passwords, API keys, tokens, or private data.

## Progress

- [x] Git and Python installed locally (initial setup reported).
- [ ] Verify local project and connect its Git remote.
- [ ] Complete Python fundamentals exercises.
- [ ] Build first small command-line project.
