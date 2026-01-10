import math
import random
import itertools

UP = 0
DOWN = 1

def cooling_velocity(T, t):
    alfa = 2.0 #so that ln(alfa+t)!=0 when t=1
    T = T / math.log(t + alfa)
    return T
    
    
"""def evaluate(state):
    value = 0
    for column in range(len(state)):
        row = state[column]
        for j in range(column+1, len(state)):
            if row == state[j]: #check row
                value += 1
            elif abs(row - state[j]) == (j-column): #check diagonal, only if not in the same row
                value += 1
    return value"""

def evaluate_2(state):
    value = 0
    same_row = {} #same value in the list
    same_diagonal_down = {} #increasing row and column by the same amount
    same_diagonal_up = {} #decreasing row and column by the same amount
    for col in range(len(state)):
        row = state[col]
        same_row[row] = same_row.get(row, 0) + 1
        same_diagonal_down[row+col] = same_diagonal_down.get(row+col, 0) + 1
        same_diagonal_up[row-col] = same_diagonal_up.get(row-col, 0) + 1
    for val in itertools.chain(same_row.values(), same_diagonal_down.values(), same_diagonal_up.values()):
        value += (val * (val-1)) // 2 #summing every conflicting queen on each row
        #formula : (k*(k-1)//2)
        #the numerator finds each queen attacking every other queen, excluding itself
        #the denominator eliminates the repetitions
        #this is basically finding every combination of 2 elements in a group 
        #of k elements without repetition 
    return value
        

def generate_random_state(n):
    state = [0] *n
    for j in range(n):
        state[j] = random.randint(0,n-1)
    return state
    
    
def generate_random_successor(state): #successor: move one queen by one row in the same column
    column = random.randint(0, len(state)-1)
    direction = random.randint(0, 1) #50% chance of moving the queen up or down
    old = state[column]
    if direction == UP:
        if state[column] > 0:
            state[column] -= 1
    else:
        if state[column] < len(state)-1:
            state[column] += 1
    if state[column] == old:
        return generate_random_successor(state)
    return state
        

def generate_all_successors(state):
    successors = []
    for j in range(len(state)):
        successor = state.copy()
        if (successor[j] < len(state)):
            successor[j] += 1 #move queen down by one
            successors.append(successor.copy())
        if (successor[j]-1 > 0):
            successor[j] -= 2 #return to original position(up by one) and then move queen up by one
            successors.append(successor.copy())    
    return successors  
        
    
def simulated_annealing(n, k): #k = iterations
    state = generate_random_state(n) #initial configuration
    T = 10.0 #to put a 90% chance on accepting a bad move initially    
    current_state = state.copy()
    
    for t in range(k):
        T = cooling_velocity(T, t)
        
        if T==0:
            return current_state
        
        next_state = generate_random_successor(current_state)
        delta_e = evaluate_2(current_state) - evaluate_2(next_state)   
        
        if delta_e > 0:
            current_state = next_state.copy()
        else:
            probability = math.exp(delta_e / T)
            if random.uniform(0.0, 1.0) <= probability:
                current_state = next_state.copy()
    return current_state, evaluate_2(current_state)
       

    

def local_beam_search(n, k): #k = number of states
    states = [] #initial configurations
    for i in range(k):
        states.append(generate_random_state(n))

    for i in range(k):
        value = -1
        successors = []
        for state in states:
            successors.extend(generate_all_successors(state))
        
        evaluated_successors = []
        for successor in successors:
            value = evaluate_2(successor)
            if value == 0:
                return successor, value
            evaluated_successors.append((value, successor))
        
        evaluated_successors.sort(key=lambda iterable: iterable[0])
        states = [successor[1] for successor in evaluated_successors[:k]]               
    best = states[0]
    return best, evaluate_2(best)