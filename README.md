Local search application as a solver for the N-Queens Problem.

Two algorithms are implemented and compared:
- Simulated Annealing
- Local Beam Search

The comparison is based on the number of attacking pairs found and is shown through the average and standard deviation of the number of attacking pairs of queens, as the parameters 'n' (number of queens) and 'k' (budget) increase.

Source files:
- algorithms.py
Contains the implementation of:
    - 'simulated_annealing(n, k)'
    - 'local_beam_search(n, k)'
    - help methods

- main.py
Executes experimental runs for different values of 'n' and 'k', keeping track of the result during the multiple repetitions of each experiment.
Computes mean and standard deviation of the results using the 'statistics' library.
Produces a table to show the result using the 'matplotlib' library.

Standard Python Libraries:
- 'statistics':
    statistics.mean(data) returns the sum of the elements in data (iterable or sequence) over its size.
    statistics.
    statistics.stdev(data) returns the square root of the sample variance (calculated by statistics.variance(data): the sum of the square difference between the element and the mean of the sample over its size minus 1) of data (iterable)
- 'matoplotlib':
    construction and showing of a table.


Experimental Setup:
Values of n and k are powers of 2, starting from 64.
Each configuration is executed a number of times (EXECUTIONS, set to 50 if not indicated otherwise).

Instructions:
1. run main.py
2. type an arbitrary number of executions per configuration (n-k combination), otherwise type 'skip' to set it to 50.


Notes:
The algorithms used are an implementation of the simplified versions described in Russell & Norvig, Artificial Intelligence: A Modern Approach, 4th Edition.
