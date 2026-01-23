import statistics
import algorithms
import matplotlib.pyplot as plt
import time

# data = [alg, n, k, mean, std_dev]
MIN_POWER = 6
MAX_N_POWER = 8
MAX_K_POWER = 8
EXECUTIONS = 50

msg = input('insert number of executions or type "skip" to set it to 50 >> ')
if msg.lower() != 'skip':
        EXECUTIONS = int(msg)

data = []
start_time = time.perf_counter()

for n_power in range(MIN_POWER,MAX_N_POWER):
    n = 2 ** n_power
    for k_power in range(MIN_POWER,MAX_K_POWER):
        s_a_values = []
        l_b_s_values = []
        for i in range(EXECUTIONS):
            k = 2 ** k_power
            s_a_solution, s_a_value = algorithms.simulated_annealing(n,k)
            print(f"s_a: {s_a_solution}, {s_a_value}")
            s_a_values.append(s_a_value)
            l_b_s_solution, l_b_s_value = algorithms.local_beam_search(n,k)
            print(f"l_b_s: {l_b_s_solution}, {l_b_s_value}")
            l_b_s_values.append(l_b_s_value)
        
        data.append(["s_a", n, k, 
                     round(statistics.mean(s_a_values), 3), 
                    round(statistics.stdev(s_a_values), 3)])
        data.append(["l_b_s", n, k, 
                     round(statistics.mean(l_b_s_values), 3), 
                    round(statistics.stdev(l_b_s_values), 3)])
        
end_time = time.perf_counter()
time = end_time - start_time        
print(f"time:  {end_time-start_time}") 

columns = ("algorithm", "n", "k", "mean", "st_dev")
fig, ax = plt.subplots()
ax.axis('tight')
ax.axis('off')
table = ax.table(cellText=data, colLabels=columns, loc='center', 
                 cellLoc='center')
table.auto_set_font_size(False)
table.set_fontsize(12)
table.scale(1.2, 1.2)
plt.show()
