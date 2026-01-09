import math
import random

UP = 0
DOWN = 1

def cooling_velocity(T, t):
    alfa = 2.0 #so that ln(alfa+t)!=0 when t=1
    T = T / math.log(t + alfa)
    return T
    
    
def value(state):
    value = 0
    for column in range(len(state)):
        row = state[column]
        for j in range(len(state) - 1):
            if column+j < len(state):
                if state[column + j] == row: #same row
                    value += 1
                if abs(row - state[column + j]) == j: #same diagonal
                       value += 1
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
    state = generate_random_state(n) #random initial configuration
    T = 10.0 #to put a 90% chance on accepting a bad move initially    
    current_state = state
    
    for t in range(k):
        T = cooling_velocity(T, t)
        
        if T==0:
            return current_state
        
        next_state = generate_random_successor(current_state)
        delta_e = value(current_state) - value(next_state)
        
        if delta_e > 0:
            current_state = next_state
        else:
            probability = math.exp(delta_e / T)
            if random.uniform(0.0, 1.0) <= probability:
                current_state = next_state
                
    return current_state
        

def local_beam_search(n, k): #k = number of states
    states = [] #random initial configurations
    for j in range(k):
        states.append(generate_random_state(n))
    i=0 
    while i<k:
        successors = []
        for state in states:
            successors += (generate_all_successors(state))
            
        for successor in successors:
            m = 0
            min_value = value(states[m])
            
            for s in range(len(states)):
                if value(states[s]) < min_value:
                    m = s
                    min_value = value(states[m])
                
            if value(successor) < min_value:
                states[m] = successor
                    
            if value(successor) == 0:
                return successor
        i += 1
    best = states[0]
    for state in states:
        if value(state) < value(best):
            best = state
    return best