# round_robin.py

def schedule(processes, quantum):
    """
    processes: list of dicts
    quantum: int
    returns: (results, gantt)
    """

    n = len(processes)

    remaining = {}
    arrival = {}
    burst = {}

    for p in processes:
        pid = p["pid"]
        arrival[pid] = p["arrival"]
        burst[pid] = p["burst"]
        remaining[pid] = p["burst"]

    time = 0
    completed = 0
    queue = []
    gantt = []

    arrived = set()

    while completed < n:
        # add arrived processes
        for pid in arrival:
            if arrival[pid] <= time and pid not in arrived and remaining[pid] > 0:
                queue.append(pid)
                arrived.add(pid)

        if not queue:
            time += 1
            continue

        pid = queue.pop(0)

        start = time
        exec_time = min(quantum, remaining[pid])
        time += exec_time
        remaining[pid] -= exec_time
        gantt.append((pid, start, time))

        # check new arrivals
        for p in arrival:
            if arrival[p] <= time and p not in arrived and remaining[p] > 0:
                queue.append(p)
                arrived.add(p)

        if remaining[pid] > 0:
            queue.append(pid)
        else:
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
