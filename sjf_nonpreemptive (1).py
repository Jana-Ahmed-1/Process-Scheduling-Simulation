# sjf_nonpreemptive.py
class Process:
    def __init__(self, pid, arrival, burst):
        self.pid = pid
        self.arrival = arrival
        self.burst = burst
        self.start = 0
        self.finish = 0
        self.waiting = 0
        self.turnaround = 0

def sjf_non_preemptive(processes):
    time = 0
    completed = []
    gantt = []
    processes.sort(key=lambda p: p.arrival)
    while processes:
        ready = [p for p in processes if p.arrival <= time]
        if not ready:
            time += 1
            continue
        current = min(ready, key=lambda p: p.burst)
        processes.remove(current)
        current.start = time
        current.finish = time + current.burst
        current.turnaround = current.finish - current.arrival
        current.waiting = current.turnaround - current.burst
        gantt.append((current.pid, current.start, current.finish))
        time = current.finish
        completed.append(current)
    return completed, gantt

def schedule(process_list):
    processes = [Process(p["pid"], p["arrival"], p["burst"]) for p in process_list]
    completed, gantt = sjf_non_preemptive(processes)
    result = [{"pid": p.pid, "waiting": p.waiting, "turnaround": p.turnaround} for p in completed]
    return result, gantt

def main():
    n = int(input("Number of processes: "))
    processes = [Process(f"P{i}", int(input(f"Arrival P{i}: ")), int(input(f"Burst P{i}: "))) for i in range(1, n+1)]
    completed, gantt = sjf_non_preemptive(processes)
    print("\nPID  Arrival  Burst  Start  Finish  Waiting  Turnaround")
    for p in completed:
        print(f"{p.pid:<4} {p.arrival:<8} {p.burst:<6} {p.start:<6} {p.finish:<7} {p.waiting:<8} {p.turnaround}")
    print("\nGantt Chart:")
    for pid, start, end in gantt:
        print(f"{pid}: {start} → {end}")

if __name__ == "__main__":
    main()
