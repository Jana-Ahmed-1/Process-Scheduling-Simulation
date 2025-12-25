# main.py
import os

import fcfs_alg as fcfs
import sjf_nonpreemptive as sjfnp
import sjf_preemptive as sjfp
import priority_nonpreemptive as pnp
import priority_preemptive as pp
import round_robin as rr


def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')


def print_results(result, gantt):
    print("\nPID | Waiting | Turnaround")
    print("-" * 30)

    tw = tt = 0
    for p in result:
        tw += p["waiting"]
        tt += p["turnaround"]
        print(f"{p['pid']:<3} | {p['waiting']:<7} | {p['turnaround']}")

    n = len(result)
    print(f"\nAverage Waiting Time = {tw / n:.2f}")
    print(f"Average Turnaround Time = {tt / n:.2f}")

    print("\nGantt Chart:")
    for pid, start, end in gantt:
        print(f"{pid}: {start} → {end}")


def get_processes(priority=False):
    n = int(input("Enter number of processes: "))
    processes = []

    for i in range(1, n + 1):
        pid = f"P{i}"
        arrival = int(input(f"Arrival time of {pid}: "))
        burst = int(input(f"Burst time of {pid}: "))

        if priority:
            pr = int(input(f"Priority of {pid}: "))
            processes.append(
                {"pid": pid, "arrival": arrival, "burst": burst, "priority": pr}
            )
        else:
            processes.append(
                {"pid": pid, "arrival": arrival, "burst": burst}
            )

    return processes


def main_menu():
    while True:
        clear_screen()
        print("=" * 45)
        print("CPU SCHEDULING SIMULATOR (CLI)")
        print("=" * 45)
        print("1. FCFS")
        print("2. SJF Non-Preemptive")
        print("3. SJF Preemptive")
        print("4. Priority Non-Preemptive")
        print("5. Priority Preemptive")
        print("6. Round Robin")
        print("0. Exit")

        choice = input("\nEnter choice: ")

        if choice == "1":
            p = get_processes()
            r, g = fcfs.schedule(p)
            print_results(r, g)

        elif choice == "2":
            p = get_processes()
            r, g = sjfnp.schedule(p)
            print_results(r, g)

        elif choice == "3":
            p = get_processes()
            r, g = sjfp.schedule(p)
            print_results(r, g)

        elif choice == "4":
            p = get_processes(priority=True)
            r, g = pnp.schedule(p)
            print_results(r, g)

        elif choice == "5":
            p = get_processes(priority=True)
            r, g = pp.schedule(p)
            print_results(r, g)

        elif choice == "6":
            p = get_processes()
            q = int(input("Enter Time Quantum: "))
            r, g = rr.schedule(p, q)
            print_results(r, g)

        elif choice == "0":
            break

        else:
            print("Invalid choice!")

        input("\nPress Enter to continue...")


if __name__ == "__main__":
    main_menu()
