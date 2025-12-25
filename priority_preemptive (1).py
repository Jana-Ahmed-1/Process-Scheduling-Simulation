# priority_preemptive.py

def schedule(processes):
    """
    processes: list of dicts
    returns: (result, gantt)
    """

    n = len(processes)

    remaining = {}
    arrival = {}
    burst = {}
    priority = {}

    for p in processes:
        pid = p["pid"]
        arrival[pid] = p["arrival"]
        burst[pid] = p["burst"]
        priority[pid] = p["priority"]
        remaining[pid] = p["burst"]

    time = 0
    completed = 0
    gantt = []

    last_pid = None
    start_time = 0

    while completed < n:
        # get available processes
        available = [
            pid for pid in remaining
            if arrival[pid] <= time and remaining[pid] > 0
        ]

        if not available:
            time += 1
            continue

        # select highest priority (lower number = higher priority)
        pid = min(available, key=lambda x: priority[x])

        if pid != last_pid:
            if last_pid is not None:
                gantt.append((last_pid, start_time, time))
            start_time = time
            last_pid = pid

        remaining[pid] -= 1
        time += 1

        if remaining[pid] == 0:
            gantt.append((pid, start_time, time))
            last_pid = None
            completed += 1

    # calculate WT & TAT
    result = []
    for pid in burst:
        finish = max(end for p, _, end in gantt if p == pid)
        tat = finish - arrival[pid]
        wt = tat - burst[pid]

        result.append({
            "pid": pid,
            "waiting": wt,
            "turnaround": tat
        })

    return result, gantt
