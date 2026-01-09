import algorithms

k = 10
n = 8


state = algorithms.generate_random_state(n)
print("initial state")
print(state)
next_state = algorithms.generate_random_successor(state)
print("random successor")
print(next_state)    
successors = algorithms.generate_all_successors(state)
print("all successors")
for el in successors:
    print(el)
    
    
s_a_solution = algorithms.simulated_annealing(n,k)
l_b_s_solution = algorithms.local_beam_search(n,k)
print(f"simulated annealing: {s_a_solution}\n"
      + f"local beam search: {l_b_s_solution}")