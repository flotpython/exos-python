import random
import time
import threading

class AntColony:
    def __init__(self, distances, n_ants, n_best, n_iterations, decay, alpha: float = 1, beta: float = 2):
        """
        Initialize the ant colony.

        Parameters:
        - distances: matrix of distances between cities
        - n_ants: number of ants per iteration
        - n_best: number of best paths that deposit pheromones
        - n_iterations: number of iterations of the algorithm
        - decay: pheromone evaporation rate (between 0 and 1)
        - alpha: weight of the pheromones (α)
        - beta: weight of the heuristic (β)
        """
        self.distances = distances
        self.n_ants = n_ants
        self.n_best = n_best
        self.n_iterations = n_iterations
        self.decay = decay
        self.alpha = alpha
        self.beta = beta

        # Initialize the pheromone matrix
        n = len(distances)
        self.pheromones = [[1.0 for _ in range(n)] for _ in range(n)]

        # Variables for the best path found
        self.best_path = None
        self.best_distance = float('inf')

        # All city indices
        self.all_indices = range(n)
