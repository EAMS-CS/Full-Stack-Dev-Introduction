# Full-Stack Development: Day 1

These notes and Python examples follow the topics in
[CS Club Meeting Slides - Day 1](./CS%20Club%20Meeting%20Slides%20-%20Day%201.pdf).
They introduce how the parts of a web application fit together and how Git and
GitHub support teamwork.

## Lesson files

- [full-stack-glossary.md](./full-stack-glossary.md) — key terms, the three
  application layers, and the web/mobile and framework comparisons from the
  slides
- [git-github.md](./git-github.md) — the Git workflow, branches, pull requests,
  and safe repository habits
- [request_flow.py](./request_flow.py) — a small simulation of a browser
  request reaching a server
- [full_stack_layers.py](./full_stack_layers.py) — a toy app showing frontend,
  backend, and database responsibilities
- [api_json.py](./api_json.py) — a local example of REST-style methods and JSON
  request/response data

## Try the Python examples

Python 3 is required. Run each example from this directory:

```bash
python request_flow.py
python full_stack_layers.py
python api_json.py
```

The examples use only Python's standard library. They run locally and do not
start a web server or connect to a real database. Python is used here to make
the ideas easy to explore; the slides' example stack is React, Express, and
PostgreSQL, with JavaScript on the frontend and backend.

## Suggested order

1. Read the glossary to learn the vocabulary and application layers.
2. Run `request_flow.py` to follow a request from a browser to a server.
3. Run `full_stack_layers.py` and `api_json.py` to explore app logic, data, and
   API messages.
4. Read `git-github.md` and practice the workflow in your own repository.
