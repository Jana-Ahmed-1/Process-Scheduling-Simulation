# fcfs_alg.py
class Process:
    def __init__(self, pid, arrival, burst):
        self.pid = pid
        self.arrival = arrival
        self.burst = burst
        self.start = 0
        self.finish = 0
        self.waiting = 0
        self.turnaround = 0

def fcfs(processes):
    time = 0
    gantt = []
    processes.sort(key=lambda p: p.arrival)
    for p in processes:
        if time < p.arrival:
            time = p.arrival
        p.start = time
        p.finish = time + p.burst
        p.turnaround = p.finish - p.arrival
        p.waiting = p.turnaround - p.burst
        gantt.append((p.pid, p.start, p.finish))
        time = p.finish
    return processes, gantt

def schedule(process_list):
    processes = [Process(p["pid"], p["arrival"], p["burst"]) for p in process_list]
    completed, gantt = fcfs(processes)
    result = [{"pid": p.pid, "waiting": p.waiting, "turnaround": p.turnaround} for p in completed]
    return result, gantt

def main():
    n = int(input("Number of processes: "))
    processes = [Process(f"P{i}", int(input(f"Arrival P{i}: ")), int(input(f"Burst P{i}: "))) for i in range(1, n+1)]
    completed, gantt = fcfs(processes)
    print("\nPID  Arrival  Burst  Start  Finish  Waiting  Turnaround")
    for p in completed:
        print(f"{p.pid:<4} {p.arrival:<8} {p.burst:<6} {p.start:<6} {p.finish:<7} {p.waiting:<8} {p.turnaround}")
    print("\nGantt Chart:")
    for pid, start, end in gantt:
        print(f"{pid}: {start} → {end}")

if __name__ == "__main__":
    main()
