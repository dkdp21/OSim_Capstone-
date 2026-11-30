# OSim – Integrated OS Resource Management Simulator

## Project overview
OSim is one menu-driven Python application that demonstrates three major Operating System topics:
1. CPU scheduling: FCFS, non-preemptive SJF and Round Robin.
2. Memory management: FIFO, LRU and Optimal page replacement.
3. Deadlock management: Banker's safety algorithm.

The application also saves CSV/JSON result files and an activity log.

## Requirements
- Python 3.9 or newer
- No third-party Python packages are required.

## Run
Open a terminal in this folder and execute:

```bash
python main.py
```

On Windows, you can also double-click `run.bat`.
On Linux/macOS, run `bash run.sh`.

## Menu
1. CPU Scheduling – choose FCFS, SJF or Round Robin.
2. Memory Management – enter frame count; compare FIFO, LRU and OPT.
3. Deadlock Management – run Banker's safety check on the included sample.
4. Exit.

## Test
```bash
python -m unittest discover -s tests -v
```

## Output files
The application creates these files inside `outputs/`:
- `cpu_results.csv`
- `cpu_summary.json`
- `memory_comparison.csv`
- `memory_trace.json`
- `bankers_result.json`
- `activity.log`

## Project structure
```text
OSim_Capstone/
├── main.py
├── README.md
├── run.bat
├── run.sh
├── osim/
│   ├── __init__.py
│   ├── cpu_scheduling.py
│   ├── memory_management.py
│   ├── deadlock.py
│   └── reporting.py
├── tests/
│   └── test_osim.py
└── outputs/
```

## Limitations
This is an educational simulator. It models selected algorithms using sample data; it does not change or control the real computer's operating-system scheduler, RAM allocation, or disk hardware.

## Academic integrity
Understand the algorithms, run the application yourself, capture your own screenshots, and be prepared to explain the code during the practical.
