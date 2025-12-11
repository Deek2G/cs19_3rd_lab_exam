import pandas as pd
from collections import deque

# --- Global Helper Functions ---

def calculate_metrics(processes):
    """Calculates Turnaround Time and Waiting Time for all processes."""
    total_tat = 0
    total_wt = 0
    
    for p in processes:
        p['turnaround_time'] = p['completion_time'] - p['arrival_time']
        p['waiting_time'] = p['turnaround_time'] - p['burst_time']
        total_tat += p['turnaround_time']
        total_wt += p['waiting_time']
    
    avg_tat = total_tat / len(processes)
    avg_wt = total_wt / len(processes)
    
    return avg_tat, avg_wt

def print_results(processes, avg_tat, avg_wt, gantt_chart, algorithm_name):
    """Prints the Gantt chart and performance metrics."""
    print(f"\n{'='*50}")
    print(f"### Results for {algorithm_name} ###")
    print(f"{'='*50}")

    # 1. Gantt Chart
    print("\n--- Gantt Chart (Execution Order) ---")
    
    gantt_str = "|"
    time_str = "0"
    
    # Create the text representation of the Gantt Chart
    for entry in gantt_chart:
        pid_display = f" {entry['pid']} "
        padding = " " * (entry['end_time'] - entry['start_time'] - 1)
        
        # Adjust padding for visual alignment (important for single-unit runs)
        if entry['end_time'] - entry['start_time'] == 1:
             padding = ""

        gantt_str += pid_display + padding + "|"
        
        # Calculate spacing for time marker
        # We need to calculate the difference between the current length of the string 
        # and the length up to the last time marker.
        current_len = len(gantt_str.split('|')[-2])
        last_len = len(time_str.split()[-1]) if len(time_str.split()) > 0 else 0
        
        # Simple string-based spacing
        time_str += " " * (len(pid_display) + len(padding) - len(str(entry['end_time']))) + str(entry['end_time'])
    
    print(gantt_str)
    print(time_str)
    
    print("\n")
    
    # 2. Performance Table
    df = pd.DataFrame(processes)
    df = df[['pid', 'arrival_time', 'burst_time', 'completion_time', 'turnaround_time', 'waiting_time']]
    
    print("\n--- Process Details ---")
    print(df.to_string(index=False))

    # 3. Average Times
    print("\n--- Performance Metrics ---")
    print(f"Average Waiting Time: {avg_wt:.2f}")
    print(f"Average Turnaround Time: {avg_tat:.2f}")

# --- Scheduling Algorithms ---

def fcfs_scheduling(processes):
    """Simulates the First Come First Serve (FCFS) non-preemptive algorithm."""
    # Work on a copy of processes to avoid modifying the original list
    fcfs_processes = [p.copy() for p in processes] 
    
    # Sort by Arrival Time
    fcfs_processes.sort(key=lambda x: x['arrival_time'])
    
    current_time = 0
    gantt_chart = []
    
    for p in fcfs_processes:
        # If the CPU is idle, advance current_time to the process's arrival time
        if current_time < p['arrival_time']:
            current_time = p['arrival_time']
            
        p['start_time'] = current_time
        p['completion_time'] = current_time + p['burst_time']
        
        # Record the execution in the Gantt Chart
        gantt_chart.append({
            'pid': p['pid'], 
            'start_time': current_time, 
            'end_time': p['completion_time']
        })
        
        current_time = p['completion_time']
    
    # Ensure final output is sorted by PID
    fcfs_processes.sort(key=lambda x: int(x['pid'].replace('P', '')))
    
    avg_tat, avg_wt = calculate_metrics(fcfs_processes)
    print_results(fcfs_processes, avg_tat, avg_wt, gantt_chart, "First Come First Serve (FCFS)")

def round_robin_scheduling(processes, time_quantum):
    """Simulates the Round Robin (RR) preemptive algorithm. (FIXED)"""
    # Working copy of processes, including remaining_time and completion/start tracking
    rr_processes = [p.copy() for p in processes]
    for p in rr_processes:
        p['remaining_time'] = p['burst_time']
        p['start_time'] = -1
        p['completion_time'] = -1

    # Sort the initial list by arrival time for initial population
    rr_processes.sort(key=lambda x: x['arrival_time'])
    
    # Ready queue stores process indices (index into rr_processes)
    ready_queue = deque()
    
    current_time = 0
    gantt_chart = []
    
    # FIX: This must be an integer counter, not an empty list.
    completed_processes = 0 
    
    # Keep track of which process has already been added to the ready queue
    process_index = 0

    # FIX: Loop condition must check if the counter is less than the total number of processes
    while completed_processes < len(rr_processes): 
        # 1. Add arrived processes to the ready queue
        # Processes are added *in order of arrival*
        while process_index < len(rr_processes) and rr_processes[process_index]['arrival_time'] <= current_time:
            ready_queue.append(process_index)
            process_index += 1
            
        # 2. Check for idle CPU
        if not ready_queue and process_index < len(rr_processes):
            # No process in queue, but more will arrive. Skip time to the next arrival.
            current_time = rr_processes[process_index]['arrival_time']
            # Re-check for arrival after time skip
            while process_index < len(rr_processes) and rr_processes[process_index]['arrival_time'] <= current_time:
                ready_queue.append(process_index)
                process_index += 1

        # 3. Execute the process
        if ready_queue:
            p_idx = ready_queue.popleft()
            p = rr_processes[p_idx]
            
            # Record start time if it's the first time running
            if p['start_time'] == -1:
                p['start_time'] = current_time
            
            # Determine execution time (min of quantum and remaining time)
            exec_time = min(time_quantum, p['remaining_time'])
            
            start_run_time = current_time
            current_time += exec_time
            p['remaining_time'] -= exec_time
            
            # Record the execution in the Gantt Chart
            gantt_chart.append({
                'pid': p['pid'], 
                'start_time': start_run_time, 
                'end_time': current_time
            })
            
            # Add newly arrived processes during the execution time slice
            # This is key for preemptive scheduling during the quantum
            while process_index < len(rr_processes) and rr_processes[process_index]['arrival_time'] <= current_time:
                ready_queue.append(process_index)
                process_index += 1

            # Check if the process finished
            if p['remaining_time'] == 0:
                p['completion_time'] = current_time
                
                # FIX: This line is now correct because completed_processes is an integer.
                completed_processes += 1 
            else:
                # Preempted: add back to the end of the ready queue
                ready_queue.append(p_idx)

    # Final sort by PID for consistent output
    rr_processes.sort(key=lambda x: int(x['pid'].replace('P', ''))) 

    avg_tat, avg_wt = calculate_metrics(rr_processes)
    print_results(rr_processes, avg_tat, avg_wt, gantt_chart, f"Round Robin (Time Quantum: {time_quantum})")

# --- Main Program Function ---

def main():
    """Main function to handle input and run the simulations."""
    print("Welcome to the CPU Scheduling Simulator")
    
    while True:
        try:
            num_processes = int(input("Enter the number of processes: "))
            if num_processes <= 0:
                print("Number of processes must be greater than 0.")
                continue
            break
        except ValueError:
            print("Invalid input. Please enter an integer.")

    processes = []
    for i in range(num_processes):
        while True:
            try:
                print(f"\n--- Process P{i+1} ---")
                at = int(input(f"Enter Arrival Time for P{i+1}: "))
                bt = int(input(f"Enter Burst Time for P{i+1}: "))
                if bt <= 0:
                    print("Burst Time must be greater than 0.")
                    continue
                
                processes.append({
                    'pid': f'P{i+1}',
                    'arrival_time': at,
                    'burst_time': bt
                })
                break
            except ValueError:
                print("Invalid input. Please enter an integer for time.")
    
    while True:
        try:
            quantum = int(input("\nEnter the Time Quantum for Round Robin: "))
            if quantum <= 0:
                print("Time Quantum must be greater than 0.")
                continue
            break
        except ValueError:
            print("Invalid input. Please enter an integer.")

    print("\nStarting Simulations...")
    
    # 1. FCFS Simulation (Non-Preemptive)
    fcfs_scheduling(processes)
    
    # 2. Round Robin Simulation (Preemptive)
    round_robin_scheduling(processes, quantum)

if __name__ == "__main__":
    main()