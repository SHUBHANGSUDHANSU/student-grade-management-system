# Student Grade Management System (DSA Demo)

A project demonstrating core DSA concepts with **three interfaces**:
- CLI (menu-driven, Python)
- GUI (Tkinter, Python)
- Web UI (React + Vite)

React Web UI now persists student data in browser `localStorage`, so added/updated records remain after refresh.

## Live Website
- Vercel: [https://frontend-delta-one-rzvmdas42n.vercel.app](https://frontend-delta-one-rzvmdas42n.vercel.app)

## DSA Concepts Implemented
- **Array + Hash Map**: `list[dict]` student storage
- **Bubble Sort (manual)**: ascending/descending ranking by average, no built-in sort
- **Linear Search**: partial name matching
- **Binary Search (manual)**: average lookup after manual sorting
- **Single-pass Statistics**: class metrics and grade distribution in O(n)

## Grade Scale
- 90-100 -> A+
- 80-89 -> A
- 70-79 -> B
- 60-69 -> C
- 50-59 -> D
- below 50 -> F

## Run Python Versions
```bash
python main.py cli
python main.py gui
```

or:

```bash
python main.py
```

## Run React Website
```bash
cd frontend
npm install
npm run dev
```

Open the local URL shown by Vite (usually `http://localhost:5173`).

## Files
- `student_manager.py`: DSA logic and data operations
- `cli_app.py`: CLI version
- `gui_app.py`: Tkinter GUI version
- `main.py`: launcher
- `frontend/`: React website version (smooth UI)

Python mode uses only standard library modules.
React mode requires Node.js + npm.
