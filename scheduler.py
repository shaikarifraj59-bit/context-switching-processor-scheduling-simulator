
# STEP 6: CPU SCHEDULING WITH CONTEXT SWITCH OVERHEAD

from context_switch import RegisterContext

processes = [
    {"pid": "P1", "arrival": 0, "burst": 4, "priority": 3},
    {"pid": "P2", "arrival": 2, "burst": 6, "priority": 1},
    {"pid": "P3", "arrival": 4, "burst": 2, "priority": 2}
]

# Context switch overhead
CONTEXT_SWITCH_OVERHEAD = 1

contexts = {}
current_pid = None
time = 0
timeline = []


# Initialize register contexts
def initialize():

    global contexts, current_pid, time, timeline

    contexts = {
        p["pid"]: RegisterContext(p["pid"])
        for p in processes
    }

    # Store initial register values
    for ctx in contexts.values():
        ctx.saved_registers = {
            "PC": ctx.PC,
            "SP": ctx.SP,
            "R1": ctx.R1,
            "R2": ctx.R2
        }

    current_pid = None
    time = 0
    timeline = []

# CPU dispatch and context switching
# CPU dispatch and context switching
def dispatch(pid):

    global current_pid, time, timeline

    if current_pid != pid:

        if current_pid is not None:

            contexts[current_pid].save_context()

            print("\nCPU switching from", current_pid, "to", pid)

            switch_start = time
            time += CONTEXT_SWITCH_OVERHEAD
            timeline.append(("CS", switch_start, time))

            print("Context switch overhead:", CONTEXT_SWITCH_OVERHEAD)

        contexts[pid].restore_context()

        current_pid = pid
# Execute a process
def execute(pid, duration):

    global time, timeline

    dispatch(pid)

    start = time
    time += duration
    timeline.append((pid, start, time))

    # Update simulated register values
    contexts[pid].PC += duration
    contexts[pid].R1 += duration

    print(pid, ":", start, "to", time)

# Display CPU Gantt Chart
def display_gantt_chart():

    print("\n===== CPU GANTT CHART =====")

    for pid, start, end in timeline:
        print("|", pid, "|", end=" ")

    print("\n")

    for pid, start, end in timeline:
        print(start, "    ", end, "   ", end="")

    print()

# Display Performance Metrics

def display_metrics():
    print("\n===== PERFORMANCE METRICS =====")

    total_burst = sum(p["burst"] for p in processes)

    print("\nPID\tWaiting\tTurnaround\tResponse")

    for p in processes:

        pid = p["pid"]

        starts = [start for name, start, end in timeline if name == pid]
        ends = [end for name, start, end in timeline if name == pid]

        first_start = min(starts)
        completion = max(ends)

        turnaround = completion - p["arrival"]
        waiting = turnaround - p["burst"]
        response = first_start - p["arrival"]

        print(pid, "\t", waiting, "\t", turnaround, "\t\t", response)

    utilization = (total_burst / time) * 100

    print("\nCPU Utilization:", round(utilization, 2), "%")

    # Performance Analysis


    print("\n===== PERFORMANCE ANALYSIS =====")

    total_burst = sum(p["burst"] for p in processes)
    total_time = time

    cpu_utilization = (total_burst / total_time) * 100

    print("Total CPU Execution Time:", total_burst)
    print("Total Simulation Time:", total_time)
    print("CPU Utilization:", round(cpu_utilization, 2), "%")

    print("\nScheduling Algorithm Analysis:")

    print("FCFS: Executes processes in arrival order.")
    print("Round Robin: Gives each process a fixed time quantum.")
    print("Priority: Executes the process with the highest priority.")

# FCFS Scheduling
def fcfs():

    global time

    initialize()

    print("\n===== FCFS SCHEDULING =====")

    for p in sorted(processes, key=lambda x: x["arrival"]):

        if time < p["arrival"]:
            time = p["arrival"]

        execute(p["pid"], p["burst"])


# Round Robin Scheduling
def round_robin():

    global time

    initialize()

    print("\n===== ROUND ROBIN SCHEDULING =====")

    quantum = 2

    remaining = {
        p["pid"]: p["burst"] for p in processes
    }

    ready = []
    completed = []

    while len(completed) < len(processes):

        for p in processes:
            if (p["arrival"] <= time
                and p["pid"] not in completed
                and p["pid"] not in ready):
                ready.append(p["pid"])

        if not ready:
            time += 1
            continue

        pid = ready.pop(0)

        duration = min(quantum, remaining[pid])

        execute(pid, duration)

        remaining[pid] -= duration

        for p in processes:
            if (p["arrival"] <= time
                and p["pid"] not in completed
                and p["pid"] not in ready
                and p["pid"] != pid):
                ready.append(p["pid"])

        if remaining[pid] == 0:
            completed.append(pid)
        else:
            ready.append(pid)


# Priority Scheduling
def priority_scheduling():

    global time

    initialize()

    print("\n===== PRIORITY SCHEDULING =====")

    completed = []

    while len(completed) < len(processes):

        available = [
            p for p in processes
            if p["arrival"] <= time
            and p["pid"] not in completed
        ]

        if not available:
            time += 1
            continue

        selected = min(
            available,
            key=lambda x: x["priority"]
        )

        execute(selected["pid"], selected["burst"])

        completed.append(selected["pid"])


# Performance Analysis
def performance_analysis():

    print("\n===== PERFORMANCE ANALYSIS =====")

    total_burst = sum(p["burst"] for p in processes)
    total_time = time

    cpu_utilization = (total_burst / total_time) * 100

    print("Total CPU Execution Time:", total_burst)
    print("Total Simulation Time:", total_time)
    print("CPU Utilization:", round(cpu_utilization, 2), "%")

    print("\nScheduling Algorithm Analysis:")

    print("FCFS: Executes processes in arrival order.")
    print("Round Robin: Gives each process a fixed time quantum.")
    print("Priority: Executes the process with the highest priority.")