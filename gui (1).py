import customtkinter as ctk
import threading
from tkinter import messagebox

import fcfs_alg as fcfs
import round_robin as rr
import priority_nonpreemptive as pnp
import priority_preemptive as pp
import sjf_nonpreemptive as sjfnp
import sjf_preemptive as sjfp

ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")


class CPUSchedulerGUI(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("CPU Scheduling Simulator")
        self.geometry("820x600")
        self.resizable(False, False)

        ctk.CTkLabel(
            self, text="CPU Scheduling Simulator", font=("Arial", 22, "bold")
        ).pack(pady=10)

        # Algorithm selection
        self.algorithm = ctk.StringVar()
        ctk.CTkLabel(self, text="Select Algorithm").pack()
        ctk.CTkOptionMenu(
            self,
            variable=self.algorithm,
            values=[
                "FCFS",
                "Round Robin",
                "Priority (Non-Preemptive)",
                "Priority (Preemptive)",
                "SJF (Non-Preemptive)",
                "SJF (Preemptive)",
            ],
        ).pack(pady=5)

        # Input table
        table = ctk.CTkFrame(self)
        table.pack(pady=10)

        headers = ["PID", "Arrival", "Burst", "Priority"]
        for i, h in enumerate(headers):
            ctk.CTkLabel(table, text=h).grid(row=0, column=i, padx=10)

        self.entries = []
        for r in range(1, 6):
            row = []
            for c in range(4):
                e = ctk.CTkEntry(table, width=90)
                e.grid(row=r, column=c, padx=5, pady=4)
                row.append(e)
            self.entries.append(row)

        # Quantum
        q_frame = ctk.CTkFrame(self)
        q_frame.pack(pady=5)
        ctk.CTkLabel(q_frame, text="Time Quantum (RR)").pack(side="left", padx=5)
        self.quantum_entry = ctk.CTkEntry(q_frame, width=80)
        self.quantum_entry.pack(side="left")

        # Run button
        ctk.CTkButton(
            self, text="Run Simulation", command=self.run_thread
        ).pack(pady=10)

        # Results
        self.result_box = ctk.CTkTextbox(self, width=760, height=240)
        self.result_box.pack(pady=10)

    def collect_processes(self):
        processes = []
        for pid, at, bt, pr in self.entries:
            if pid.get():
                processes.append({
                    "pid": pid.get(),
                    "arrival": int(at.get()),
                    "burst": int(bt.get()),
                    "priority": int(pr.get() or 0)
                })
        return processes

    def run_thread(self):
        threading.Thread(target=self.run_simulation, daemon=True).start()

    def run_simulation(self):
        try:
            algo = self.algorithm.get()
            if not algo:
                raise ValueError("Please select an algorithm")

            processes = self.collect_processes()
            if not processes:
                raise ValueError("Enter at least one process")

            if algo == "FCFS":
                result, gantt = fcfs.schedule(processes)

            elif algo == "Round Robin":
                q = int(self.quantum_entry.get())
                result, gantt = rr.schedule(processes, q)

            elif algo == "Priority (Non-Preemptive)":
                result, gantt = pnp.schedule(processes)

            elif algo == "Priority (Preemptive)":
                result, gantt = pp.schedule(processes)

            elif algo == "SJF (Non-Preemptive)":
                result, gantt = sjfnp.schedule(processes)

            elif algo == "SJF (Preemptive)":
                result, gantt = sjfp.schedule(processes)

            self.after(0, lambda: self.show_results(result, gantt))

        except Exception as e:
            msg = str(e)
            self.after(0, lambda m=msg: messagebox.showerror("Error", m))


    def show_results(self, result, gantt):
        self.result_box.delete("1.0", "end")

        tw = tt = 0
        for p in result:
            tw += p["waiting"]
            tt += p["turnaround"]
            self.result_box.insert(
                "end",
                f"{p['pid']} | WT: {p['waiting']} | TAT: {p['turnaround']}\n"
            )

        n = len(result)
        self.result_box.insert(
            "end",
            f"\nAverage Waiting Time = {tw / n:.2f}\n"
            f"Average Turnaround Time = {tt / n:.2f}\n"
        )

        self.result_box.insert("end", "\nGantt Chart:\n")
        for pid, start, end in gantt:
            self.result_box.insert("end", f"{pid}: {start} → {end}\n")


if __name__ == "__main__":
    app = CPUSchedulerGUI()
    app.mainloop()
