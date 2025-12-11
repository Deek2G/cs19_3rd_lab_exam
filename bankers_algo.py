import numpy as np
import pandas as pd

def get_input():
    """Takes user input for all matrices and vectors."""
    print("="*50)
    print("### Banker's Algorithm Input ###")
    print("="*50)
    
    # --- Get Dimensions ---
    while True:
        try:
            num_processes = int(input("Enter the number of processes (n): "))
            num_resources = int(input("Enter the number of resource types (m): "))
            if num_processes <= 0 or num_resources <= 0:
                print("Dimensions must be greater than 0.")
                continue
            break
        except ValueError:
            print("Invalid input. Please enter integers.")

    # --- Get Allocation Matrix ---
    print("\n--- Allocation Matrix (Alloc) ---")
    print(f"Enter {num_processes} rows, each with {num_resources} resource units, separated by spaces.")
    allocation = []
    for i in range(num_processes):
        while True:
            try:
                row_str = input(f"P{i} Allocation: ")
                row = list(map(int, row_str.split()))
                if len(row) != num_resources:
                    print(f"Error: Must enter exactly {num_resources} values.")
                    continue
                if any(r < 0 for r in row):
                    print("Error: Resource amounts cannot be negative.")
                    continue
                allocation.append(row)
                break
            except ValueError:
                print("Invalid input format. Please enter space-separated integers.")

    # --- Get Maximum Matrix ---
    print("\n--- Maximum Matrix (Max) ---")
    print(f"Enter {num_processes} rows, each with {num_resources} maximum resource units.")
    maximum = []
    for i in range(num_processes):
        while True:
            try:
                row_str = input(f"P{i} Maximum: ")
                row = list(map(int, row_str.split()))
                if len(row) != num_resources:
                    print(f"Error: Must enter exactly {num_resources} values.")
                    continue
                
                # Check that Allocation <= Maximum
                if not all(allocation[i][j] <= row[j] for j in range(num_resources)):
                    print("Error: Maximum request must be greater than or equal to current Allocation.")
                    # Provide Max row again, but without changing the allocation that's already taken.
                    continue 
                
                maximum.append(row)
                break
            except ValueError:
                print("Invalid input format. Please enter space-separated integers.")

    # --- Get Available Vector ---
    print("\n--- Available Vector (Available) ---")
    while True:
        try:
            avail_str = input(f"Enter {num_resources} available resource units: ")
            available = list(map(int, avail_str.split()))
            if len(available) != num_resources:
                print(f"Error: Must enter exactly {num_resources} values.")
                continue
            if any(r < 0 for r in available):
                print("Error: Resource amounts cannot be negative.")
                continue
            break
        except ValueError:
            print("Invalid input format. Please enter space-separated integers.")
            
    # Convert lists to NumPy arrays for easier matrix math
    return num_processes, num_resources, np.array(allocation), np.array(maximum), np.array(available)


def calculate_need(allocation, maximum):
    """Calculates the Need Matrix: Max - Alloc."""
    return maximum - allocation


def check_safety(num_processes, num_resources, allocation, need, available):
    """
    Implements the Banker's Safety Algorithm to find a safe sequence.
    Returns: (is_safe, safe_sequence)
    """
    work = available.copy()
    finish = [False] * num_processes
    safe_sequence = []
    
    while len(safe_sequence) < num_processes:
        found_process = False
        
        for i in range(num_processes):
            # Condition 1: Process is not yet finished
            if not finish[i]:
                
                # Condition 2: Need <= Work (The need can be satisfied by the current Work)
                if np.all(need[i] <= work):
                    
                    # Process can be run:
                    work = work + allocation[i] # Reclaim resources
                    finish[i] = True
                    safe_sequence.append(f'P{i}')
                    found_process = True
                    
                    # Restart search from P0 (important for correctness)
                    break 
        
        # If no process was found in a full iteration, the system is unsafe
        if not found_process and len(safe_sequence) < num_processes:
            break
            
    is_safe = all(finish)
    return is_safe, safe_sequence


def display_results(is_safe, safe_sequence, allocation, maximum, need, available):
    """Displays the results in a structured format."""
    print("\n\n" + "="*50)
    print("### Banker's Algorithm Results ###")
    print("="*50)

    # 1. Display Input and Need Matrix
    resource_labels = [f'R{i}' for i in range(need.shape[1])]
    process_labels = [f'P{i}' for i in range(need.shape[0])]
    
    print("\n--- Input Matrices ---")
    df_alloc = pd.DataFrame(allocation, index=process_labels, columns=resource_labels)
    df_max = pd.DataFrame(maximum, index=process_labels, columns=resource_labels)
    df_need = pd.DataFrame(need, index=process_labels, columns=resource_labels)
    
    print("\nAllocation Matrix:")
    print(df_alloc.to_string())
    
    print("\nMaximum Matrix:")
    print(df_max.to_string())
    
    print("\nAvailable Vector:", available)
    
    print("\n--- Need Matrix (Max - Alloc) ---")
    print(df_need.to_string())
    
    # 2. Display Safety Status and Sequence
    print("\n" + "-"*30)
    if is_safe:
        print("System is in a **SAFE STATE**.")
        print(f"Safe Sequence: {' -> '.join(safe_sequence)}")
        # Trigger an image showing the concept of a safe sequence.
        print("")
    else:
        print("System is in an **UNSAFE STATE**.")
        print("Safe Sequence: NONE (Cannot find a sequence to finish all processes)")
    print("-"*30)
    
# --- Main Execution ---

if __name__ == "__main__":
    try:
        # 1. Get all inputs from the user
        N, M, Alloc, Max, Avail = get_input()
        
        # 2. Calculate the Need Matrix
        Need = calculate_need(Alloc, Max)
        
        # 3. Run the Safety Algorithm
        is_safe, safe_sequence = check_safety(N, M, Alloc, Need, Avail)
        
        # 4. Display Output
        display_results(is_safe, safe_sequence, Alloc, Max, Need, Avail)
        
    except Exception as e:
        # Catch errors gracefully, especially if numpy/pandas isn't found
        print(f"\nAn error occurred: {e}")
        print("Please ensure you have NumPy and Pandas installed (`pip install numpy pandas`) and your input format is correct.")