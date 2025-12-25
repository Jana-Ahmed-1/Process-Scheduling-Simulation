# sjf_preemptive.py
class Process:
    def __init__(self, pid, arrival, burst):
        self.pid = pid
        self.arrival = arrival
        self.burst = burst
        self.remaining = burst
        self.start = -1
        self.finish = 0
        self.waiting = 0
        self.turnaround = 0

def sjf_preemptive(processes):
    time = 0
    completed_count = 0
    n = len(processes)
    gantt = []
    last_pid = None
    while completed_count < n:
        ready = [p for p in processes if p.arrival <= time and p.remaining > 0]
        if not ready:
            time += 1
            continue
        current = min(ready, key=lambda p: p.remaining)
        if current.start == -1:
            current.start = time
        if last_pid != current.pid:
            gantt.append((current.pid, time, time + 1))
        else:
            gantt[-1] = (current.pid, gantt[-1][1], time + 1)
        last_pid = current.pid
        current.remaining -= 1
        time += 1
        if current.remaining == 0:
            current.finish = time
            current.turnaround = current.finish - current.arrival
            current.waiting = current.turnaround - current.burst
            completed_count += 1
    return processes, gantt

def schedule(process_list):
    processes = [Process(p["pid"], p["arrival"], p["burst"]) for p in process_list]
    completed, gantt = sjf_preemptive(processes)
    result = [{"pid": p.pid, "waiting": p.waiting, "turnaround": p.turnaround} for p in completed]
    return result, gantt

def main():
    n = int(input("Number of processes: "))
    processes = [Process(f"P{i}", int(input(f"Arrival P{i}: ")), int(input(f"Burst P{i}: "))) for i in range(1, n+1)]
    completed, gantt = sjf_preemptive(processes)
    print("\nPID  Arrival  Burst  Start  Finish  Waiting  Turnaround")
    for p in completed:
        print(f"{p.pid:<4} {p.arrival:<8} {p.burst:<6} {p.start:<6} {p.finish:<7} {p.waiting:<8} {p.turnaround}")
    print("\nGantt Chart:")
    for pid, start, end in gantt:
        print(f"{pid}: {start} → {end}")

if __name__ == "__main__":
    main()
