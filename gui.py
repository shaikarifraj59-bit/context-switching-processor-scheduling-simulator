import tkinter as tk
from tkinter import messagebox
import scheduler

# Add Process Function
def add_process():

    try:
        pid = pid_entry.get().strip()
        arrival = int(arrival_entry.get())
        burst = int(burst_entry.get())
        priority = int(priority_entry.get())

        if not pid or arrival < 0 or burst <= 0 or priority <= 0:
            messagebox.showerror("Error", "Enter valid process details.")
            return

        if any(p["pid"] == pid for p in scheduler.processes):
            messagebox.showerror("Error", "Process ID already exists.")
            return

        scheduler.processes.append({
            "pid": pid,
            "arrival": arrival,
            "burst": burst,
            "priority": priority
        })
        refresh_process_table()

        messagebox.showinfo("Success", pid + " added successfully!")

        pid_entry.delete(0, tk.END)
        arrival_entry.delete(0, tk.END)
        burst_entry.delete(0, tk.END)
        priority_entry.delete(0, tk.END)

    except ValueError:
        messagebox.showerror("Error", "Enter numbers for arrival, burst and priority.")

# Create main window
root = tk.Tk()
root.title("Processor Scheduling Simulator")
root.geometry("1100x950")
root.resizable(True, True)
root.configure(bg="#1e293b")


# Scrollable Main Window
scroll_container = tk.Frame(root)
scroll_container.pack(fill="both", expand=True)

scroll_canvas = tk.Canvas(
    scroll_container,
    bg="#1e293b",
    highlightthickness=0
)
scrollbar = tk.Scrollbar(
    scroll_container,
    orient="vertical",
    command=scroll_canvas.yview
)

scroll_canvas.configure(yscrollcommand=scrollbar.set)

scrollbar.pack(side="right", fill="y")
scroll_canvas.pack(side="left", fill="both", expand=True)

content_frame = tk.Frame(scroll_canvas, bg="#1e293b")

scroll_canvas.create_window(
    (0, 0),
    window=content_frame,
    anchor="nw"
)

def update_scroll_region(event=None):
    scroll_canvas.update_idletasks()
    scroll_canvas.configure(
        scrollregion=scroll_canvas.bbox("all")
    )

content_frame.bind("<Configure>", update_scroll_region)
scroll_canvas.bind(
    "<Configure>",
    lambda event: scroll_canvas.itemconfig(
        scroll_canvas.find_withtag("all")[0],
        width=event.width
    )
)
# Mouse wheel scrolling
scroll_canvas.bind_all(
    "<MouseWheel>",
    lambda event: scroll_canvas.yview_scroll(
        int(-1 * (event.delta / 120)), "units"
    )
)

# Heading
title = tk.Label(
    content_frame,
    text="PROCESSOR SCHEDULING AND CONTEXT SWITCHING SIMULATOR",
    font=("Arial", 16, "bold"),
    bg="#1e293b",
    fg="white"
)
title.pack(pady=30)

# Algorithm selection
algorithm = tk.StringVar(value="FCFS")

algorithm_label = tk.Label(
    content_frame,
    text="Select Scheduling Algorithm:",
    font=("Arial", 12),
    bg="#1e293b",
    fg="white"
)
algorithm_label.pack(pady=10)

algorithm_menu = tk.OptionMenu(
    content_frame, algorithm, "FCFS", "Round Robin", "Priority"
)
algorithm_menu.pack(pady=10)


# Process Input Section
input_label = tk.Label(
    content_frame,
    text="ADD PROCESS",
    font=("Arial", 13, "bold"),
    bg="#1e293b",
    fg="white"
)
input_label.pack(pady=5)

input_frame = tk.Frame(content_frame, bg="#1e293b")
input_frame.pack(pady=5)

pid_entry = tk.Entry(input_frame, width=10)
pid_entry.insert(0, "P4")
pid_entry.grid(row=0, column=0, padx=5)

arrival_entry = tk.Entry(input_frame, width=10)
arrival_entry.insert(0, "0")
arrival_entry.grid(row=0, column=1, padx=5)

burst_entry = tk.Entry(input_frame, width=10)
burst_entry.insert(0, "5")
burst_entry.grid(row=0, column=2, padx=5)

priority_entry = tk.Entry(input_frame, width=10)
priority_entry.insert(0, "1")
priority_entry.grid(row=0, column=3, padx=5)

tk.Label(input_frame, text="PID", bg="#1e293b", fg="white").grid(row=1, column=0)
tk.Label(input_frame, text="Arrival", bg="#1e293b", fg="white").grid(row=1, column=1)
tk.Label(input_frame, text="Burst", bg="#1e293b", fg="white").grid(row=1, column=2)
tk.Label(input_frame, text="Priority", bg="#1e293b", fg="white").grid(row=1, column=3)

add_button = tk.Button(
    content_frame,
    text="ADD PROCESS",
    font=("Arial", 11, "bold"),
    bg="#16a34a",
    fg="white",
    command=add_process
)
add_button.pack(pady=10)

# Process Table
process_table_label = tk.Label(
    content_frame,
    text="PROCESS TABLE",
    font=("Arial", 13, "bold"),
    bg="#1e293b",
    fg="white"
)
process_table_label.pack(pady=5)

process_listbox = tk.Listbox(
    content_frame,
    width=75,
    height=4,
    font=("Arial", 10)
)
process_listbox.pack(pady=5)

def refresh_process_table():

    process_listbox.delete(0, tk.END)

    process_listbox.insert(
        tk.END,
        "PID       Arrival       Burst       Priority"
    )

    for p in scheduler.processes:
        process_listbox.insert(
            tk.END,
            f'{p["pid"]}          {p["arrival"]}             {p["burst"]}             {p["priority"]}'
        )

refresh_process_table()

# CPU Clock Display
clock_label = tk.Label(
    content_frame,
    text="CPU Clock: 0",
    font=("Arial", 13, "bold"),
    bg="#1e293b",
    fg="yellow"
)
clock_label.pack(pady=10)

# Current Process Display
process_label = tk.Label(
    content_frame,
    text="Current Process: Waiting",
    font=("Arial", 13, "bold"),
    bg="#1e293b",
    fg="lightgreen"
)
process_label.pack(pady=10)

# Gantt Chart
gantt_label = tk.Label(
    content_frame,
    text="CPU EXECUTION TIMELINE",
    font=("Arial", 14, "bold"),
    bg="#1e293b",
    fg="white"
)
gantt_label.pack(pady=15)

gantt_frame = tk.Frame(content_frame, bg="#1e293b")
gantt_frame.pack(pady=10)

gantt_canvas = tk.Canvas(
    gantt_frame,
    width=800,
    height=120,
    bg="white"
)
gantt_canvas.pack()

# Performance Results Display
results_label = tk.Label(
    content_frame,
    text="PERFORMANCE RESULTS WILL APPEAR HERE",
    font=("Arial", 11, "bold"),
    bg="#1e293b",
    fg="white",
    justify="left"
)
results_label.pack(pady=15)

# CPU Animation Function
def animate_gantt(index=0, x=20):

    if index >= len(scheduler.timeline):
        clock_label.config(text="CPU Clock: Completed")
        process_label.config(text="Simulation Completed!")
        return

    pid, start, end = scheduler.timeline[index]

    clock_label.config(text=f"CPU Clock: {start} - {end}")

    if pid == "CS":
        process_label.config(text="CPU Status: Context Switching")
    else:
        process_label.config(text="Current Process: " + pid)

    scale = 40
    width = (end - start) * scale

    color = "orange" if pid == "CS" else "lightblue"

    gantt_canvas.create_rectangle(
        x, 20, x + width, 65,
        fill=color,
        outline="black"
    )

    gantt_canvas.create_text(
        x + width / 2, 42,
        text=pid,
        font=("Arial", 10, "bold")
    )

    gantt_canvas.create_text(
        x, 85,
        text=str(start)
    )

    gantt_canvas.after(
        700,
        lambda: animate_gantt(index + 1, x + width)
    )

# Start Simulation Function
def start_simulation():

    choice = algorithm.get()

    if choice == "FCFS":
        scheduler.fcfs()

    elif choice == "Round Robin":
        scheduler.round_robin()

    elif choice == "Priority":
        scheduler.priority_scheduling()

    gantt_canvas.delete("all")
    clock_label.config(text="CPU Clock: 0")
    process_label.config(text="Current Process: Starting")

    scheduler.display_gantt_chart()
    scheduler.display_metrics()
    scheduler.performance_analysis()


    animate_gantt()


    # Calculate performance results
    total_burst = sum(p["burst"] for p in scheduler.processes)

    results = "===== PERFORMANCE RESULTS =====\n\n"

    results += "PID    Waiting    Turnaround    Response\n"

    total_waiting = 0
    total_turnaround = 0

    for p in scheduler.processes:
        pid = p["pid"]

        starts = [
            start for name, start, end in scheduler.timeline
            if name == pid
        ]

        ends = [
            end for name, start, end in scheduler.timeline
            if name == pid
        ]

        first_start = min(starts)
        completion = max(ends)

        turnaround = completion - p["arrival"]
        waiting = turnaround - p["burst"]
        response = first_start - p["arrival"]

        total_waiting += waiting
        total_turnaround += turnaround

        results += (
            f"{pid}       {waiting}           "
            f"{turnaround}             {response}\n"
        )

    avg_waiting = total_waiting / len(scheduler.processes)
    avg_turnaround = total_turnaround / len(scheduler.processes)
    utilization = (total_burst / scheduler.time) * 100

    results += f"\nAverage Waiting Time: {avg_waiting:.2f}"
    results += f"\nAverage Turnaround Time: {avg_turnaround:.2f}"
    results += f"\nCPU Utilization: {utilization:.2f}%"

    results_label.config(text=results)

# Reset Simulation Function
def reset_simulation():

    gantt_canvas.delete("all")

    clock_label.config(text="CPU Clock: 0")

    process_label.config(text="Current Process: Waiting")

    results_label.config(
        text="PERFORMANCE RESULTS WILL APPEAR HERE"
    )

    algorithm.set("FCFS")


# Start Button
start_button = tk.Button(
    content_frame,
    text="START SIMULATION",
    font=("Arial", 12, "bold"),
    bg="#2563eb",
    fg="white",
    command=start_simulation
)
start_button.pack(pady=20)

# Reset Button
reset_button = tk.Button(
    content_frame,
    text="RESET SIMULATION",
    font=("Arial", 12, "bold"),
    bg="#dc2626",
    fg="white",
    command=reset_simulation
)
reset_button.pack(pady=10)
# Display window
root.mainloop()

