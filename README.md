README: Operating Systems Simulation Programs

This repository contains two Python programs that simulate core concepts in Operating Systems:



**CPU Scheduling Simulator (FCFS and Round Robin)**



**Banker's Algorithm (Deadlock Avoidance)**



1\. ***Prerequisites***

Both programs require Python 3.x. The Banker's Algorithm program also requires the numpy and pandas libraries for efficient matrix handling and structured output.



Install Python: Ensure you have Python 3 installed.



Install Libraries: Open your terminal or command prompt and run the following command to install the necessary libraries:



*pip install numpy pandas*



2\. ***CPU Scheduling Simulator***

The CPU Scheduling program simulates the First Come First Serve (FCFS) and Round Robin (RR) algorithms.



A. Running the Program

Save the CPU Scheduling code as cpu\_scheduling.py.



Run the file from your terminal:



*python cpu\_scheduling.py*



B. Required Input

The program will prompt you for the following inputs:



Number of processes (N)



For each process (P1, P2, ...):



Arrival Time



Burst Time



Time Quantum (for the Round Robin simulation)



C. Output

The program will display separate results for FCFS and Round Robin, including:



Gantt Chart (Text representation of the execution timeline)



Process Details Table (Showing Completion Time, Turnaround Time, and Waiting Time for each process)



Average Waiting Time (AWT)



Average Turnaround Time (ATT)



3\. ***Banker's Algorithm Program***

The Banker's Algorithm program determines if a system's current state of resource allocation is "safe" and, if so, finds a safe execution sequence.



A. Running the Program

Save the Banker's Algorithm code as bankers\_algorithm.py.



Run the file from your terminal:



*python bankers\_algorithm.py*



B. Required Input

The program will prompt you to provide dimensions and resource matrices, where values for each vector/row are entered as space-separated integers.



Number of processes (n)



Number of resource types (m)



Allocation Matrix (Alloc): n rows of m values each. (Resources currently held)



Maximum Matrix (Max): n rows of m values each. (Maximum resources required)



Available Vector (Available): m values. (Resources currently free)



C. Output

The program will display:



The calculated Need Matrix (Max - Alloc).



Safety Status: "System is in a SAFE STATE" or "System is in an UNSAFE STATE."



Safe Sequence: If safe, the sequence of processes that can run to completion (e.g., P1 -> P3 -> P0).

