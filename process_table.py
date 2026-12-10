
class Process:

    def __init__(self, pid, arrival_time, burst_time, priority):

        self.pid = pid
        self.arrival_time = arrival_time
        self.burst_time = burst_time
        self.priority = priority
        self.remaining_time = burst_time
        self.status = "Ready"


# Creating processes

processes = [
    Process("P1", 0, 5, 2),
    Process("P2", 1, 3, 1),
    Process("P3", 2, 4, 3)
]


# Display process table

def display_process_table():

    print("\n========== PROCESS TABLE ==========")
    print("PID\tArrival\tBurst\tPriority\tRemaining\tStatus")

    for p in processes:
        print(
            p.pid,
            p.arrival_time,
            p.burst_time,
            p.priority,
            p.remaining_time,
            p.status,
            sep="\t"
        )


display_process_table()
