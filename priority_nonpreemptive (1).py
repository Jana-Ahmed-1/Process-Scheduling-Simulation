# priority_nonpreemptive.py
class Process:
    def __init__(self, pid, arrival, burst, priority):
        self.pid = pid
        self.arrival = arrival
        self.burst = burst
        self.priority = priority
        self.start = 0
        self.finish = 0
        self.waiting = 0
        self.turnaround = 0

def priority_non_preemptive(processes):
    time = 0
    completed = []
    gantt = []
    processes = sorted(processes, key=lambda p: p.arrival)
    ready = []
    while processes or ready:
        while processes and processes[0].arrival <= time:
            ready.append(processes.pop(0))
        if ready:
            current = min(ready, key=lambda p: p.priority)
            ready.remove(current)
            current.start = time
            current.finish = time + current.burst
            current.turnaround = current.finish - current.arrival
            current.waiting = current.turnaround - current.burst
            gantt.append((current.pid, current.start, current.finish))
            time = current.finish
            completed.append(current)
        else:
            time += 1
    return completed, gantt

def schedule(process_list):
    processes = [Process(p["pid"], p["arrival"], p["burst"], p["priority"]) for p in process_list]
    completed, gantt = priority_non_preemptive(processes)
    result = [{"pid": p.pid, "waiting": p.waiting, "turnaround": p.turnaround} for p in completed]
    return result, gantt

def main():
    n = int(input("Number of processes: "))
    processes = [Process(f"P{i}", int(input(f"Arrival P{i}: ")), int(input(f"Burst P{i}: ")), int(input(f"Priority P{i}: "))) for i in range(1, n+1)]
    completed, gantt = priority_non_preemptive(processes)
    print("\nPID  Arrival  Burst  Priority  Start  Finish  Waiting  Turnaround")
    for p in completed:
        print(f"{p.pid:<4} {p.arrival:<8} {p.burst:<6} {p.priority:<8} {p.start:<6} {p.finish:<7} {p.waiting:<8} {p.turnaround}")
    print("\nGantt Chart:")
    for pid, start, end in gantt:
        print(f"{pid}: {start} → {end}")

if __name__ == "__main__":
    main()
