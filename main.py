
from osim.cpu_scheduling import fcfs, sjf_non_preemptive, round_robin, average_metrics
from osim.memory_management import page_replacement
from osim.deadlock import bankers_safety
from osim.reporting import save_json, save_csv, log_activity


def sample_processes():
    return [
        {"pid": "P1", "arrival": 0, "burst": 5},
        {"pid": "P2", "arrival": 1, "burst": 3},
        {"pid": "P3", "arrival": 2, "burst": 8},
        {"pid": "P4", "arrival": 3, "burst": 6},
    ]


def show_cpu():
    jobs = sample_processes()
    print("\nCPU Scheduling: sample processes P1-P4")
    print("1. FCFS  2. SJF  3. Round Robin")
    choice = input("Choose algorithm: ").strip()

    if choice == "1":
        name, rows = "FCFS", fcfs(jobs)
    elif choice == "2":
        name, rows = "SJF", sjf_non_preemptive(jobs)
    elif choice == "3":
        q = int(input("Enter time quantum: "))
        name, rows = "Round Robin", round_robin(jobs, q)
    else:
        print("Invalid choice.")
        return

    print("\nPID | Start | Completion | Waiting | Turnaround")
    for r in rows:
        print(f'{r["pid"]:>3} | {r["start"]:>5} | {r["completion"]:>10} | {r["waiting"]:>7} | {r["turnaround"]:>10}')

    metrics = average_metrics(rows)
    print("Average metrics:", metrics)

    save_csv("cpu_results.csv", rows)
    save_json("cpu_summary.json", {"algorithm": name, **metrics, "results": rows})
    log_activity(f"CPU scheduling executed: {name}")


def show_memory():
    refs = [7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3, 2]
    frames = int(input("Enter number of frames: "))

    print("Reference string:", refs)
    results = []

    for alg in ("FIFO", "LRU", "OPT"):
        result = page_replacement(refs, frames, alg)
        results.append({
            "algorithm": alg,
            "faults": result["faults"],
            "hits": result["hits"]
        })
        print(f'{alg}: faults={result["faults"]}, hits={result["hits"]}')

    save_csv("memory_comparison.csv", results)
    save_json("memory_trace.json", {
        alg: page_replacement(refs, frames, alg)["trace"]
        for alg in ("FIFO", "LRU", "OPT")
    })
    log_activity("Memory comparison executed")


def show_deadlock():
    available = [3, 3, 2]
    allocation = [
        [0, 1, 0], [2, 0, 0], [3, 0, 2],
        [2, 1, 1], [0, 0, 2]
    ]
    maximum = [
        [7, 5, 3], [3, 2, 2], [9, 0, 2],
        [2, 2, 2], [4, 3, 3]
    ]

    result = bankers_safety(available, allocation, maximum)

    print("\nBanker's Algorithm")
    print("Safe state:", "YES" if result["safe"] else "NO")
    print("Safe sequence:", " -> ".join(result["sequence"]) if result["safe"] else "No safe sequence")

    save_json("bankers_result.json", result)
    log_activity("Banker's safety check executed")


def show_performance():
    from osim.performance_analysis import memory_graph, cpu_graph

    memory_graph()
    cpu_graph()

    print("\nPerformance graphs generated successfully!")
    print("Check the outputs folder for both graphs.")
    log_activity("Performance graphs generated")


def main():
    while True:
        print("\n========== OSIM RESOURCE MANAGEMENT ==========")
        print("1. CPU Scheduling")
        print("2. Memory Management")
        print("3. Deadlock Management")
        print("4. Performance Analysis (Graphs)")
        print("5. Exit")

        choice = input("Enter choice: ").strip()

        try:
            if choice == "1":
                show_cpu()
            elif choice == "2":
                show_memory()
            elif choice == "3":
                show_deadlock()
            elif choice == "4":
                show_performance()
            elif choice == "5":
                print("Thank you for using OSIM.")
                break
            else:
                print("Please enter a number from 1 to 5.")

        except ValueError as e:
            print("Input error:", e)
            log_activity(f"Input error: {e}")
        except Exception as e:
            print("Unexpected error:", e)
            log_activity(f"Unexpected error: {e}")


if __name__ == "__main__":
    main()
