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

    def compute_path_distance(self, path):
        """
        Compute the total distance of a path.

        Parameter:
        - path: list of indices giving the order of the cities

        Returns:
        - The total distance of the path
        """
        total = 0
        n = len(path)
        for i in range(n):
            # The modulo closes the tour: the last city connects back to the first
            total += self.distances[path[i]][path[(i + 1) % n]]
        return total

    def generate_ant_path(self):
        """
        Generate a complete path for one ant.

        Returns:
        - A tuple (path, distance) for the ant
        """
        # Start from a random city
        path = [random.randint(0, len(self.distances) - 1)]

        # Add the other cities
        while len(path) < len(self.distances):
            next_probabilities = self.compute_move_probabilities(path)
            next_city = self.choose_next_city(next_probabilities)
            path.append(next_city)

        return (path, self.compute_path_distance(path))

    def generate_all_paths(self):
        """
        Generate all paths using the ant colony optimization algorithm.
        Specifically, each ant will generate its own path starting from a random node.

        Returns
        -------
        list
            A list of tuples, one per ant, where each tuple holds a path and its total distance.
        """
        return [self.generate_ant_path() for _ in range(self.n_ants)]

    def compute_move_probabilities(self, path):
        """
        Compute the probabilities of moving to each city.

        Parameter:
        - path: the ant's current path

        Returns:
        - List of normalized probabilities
        """
        current_city = path[-1]
        probabilities = []

        for city in self.all_indices:
            if city in path:
                probabilities.append(0)  # City already visited
            else:
                # Compute the probability using the formula
                pheromone = self.pheromones[current_city][city] ** self.alpha
                heuristic = (1.0 / self.distances[current_city][city]) ** self.beta
                probabilities.append(pheromone * heuristic)

        # Normalize the probabilities
        total = sum(probabilities)
        if total > 0:
            return [p / total for p in probabilities]
        else:
            return [0] * len(probabilities)

    def choose_next_city(self, probabilities):
        """
        Choose the next city according to the probabilities.

        Parameter:
        - probabilities: list of normalized probabilities

        Returns:
        - The index of the next city
        """
        r = random.random()
        cumulative = 0

        for i, p in enumerate(probabilities):
            cumulative += p
            if cumulative >= r:
                return i

        return len(probabilities) - 1

    def deposit_pheromones(self, all_paths):
        """
        Deposit pheromones on the best paths.

        Parameter:
        - all_paths: list of all the generated paths
        """
        # Sort the paths by distance (best to worst)
        sorted_paths = sorted(all_paths, key=lambda x: x[1])

        # Deposit pheromones on the n_best best paths
        for path, distance in sorted_paths[:self.n_best]:
            n = len(path)
            for i in range(n):
                city1, city2 = path[i], path[(i + 1) % n]
                # The shorter the path, the larger the deposit
                # (Q = 100 makes it comparable to what evaporates)
                self.pheromones[city1][city2] += 100 / distance
                # The road is the same in both directions
                self.pheromones[city2][city1] = self.pheromones[city1][city2]

    def evaporate_pheromones(self):
        """
        Evaporate the pheromones according to the decay rate.
        """
        n = len(self.pheromones)
        for i in range(n):
            for j in range(n):
                self.pheromones[i][j] *= self.decay

    def run_iteration(self):
        """
        Run one complete iteration of the algorithm.

        Returns:
        - A tuple (best_path, best_distance) for this iteration
        """
        # Generate the paths for all the ants
        all_paths = self.generate_all_paths()

        # Find the best path of this iteration
        best_iteration = min(all_paths, key=lambda x: x[1])

        # Update the global best path
        if best_iteration[1] < self.best_distance:
            self.best_path = best_iteration[0]
            self.best_distance = best_iteration[1]

        # Deposit and evaporate the pheromones
        self.deposit_pheromones(all_paths)
        self.evaporate_pheromones()

        return best_iteration

    def run(self, update_callback, stop_event):
        """
        Run the whole algorithm.

        Parameters:
        - update_callback: callback function called after each iteration
        - stop_event: threading.Event used to stop the algorithm
        """
        for iteration in range(self.n_iterations):
            # Check whether a stop was requested
            if stop_event.is_set():
                break

            # Run one iteration
            self.run_iteration()

            # Call the update callback
            update_callback(iteration, (self.best_path, self.best_distance), self.pheromones)

            # Short pause to let the interface refresh
            time.sleep(0.1)

# Usage example
if __name__ == "__main__":
    # Example distance matrix (4 cities)
    distances = [
        [0, 2, 9, 10],
        [1, 0, 6, 4],
        [15, 7, 0, 8],
        [6, 3, 12, 0]
    ]

    # Create the ant colony
    colony = AntColony(
        distances=distances,
        n_ants=3,
        n_best=5,
        n_iterations=100,
        decay=0.95,
        alpha=1,
        beta=2
    )

    # Create a stop event
    stop_event = threading.Event()

    # Define a callback function
    def update_callback(iteration, best, pheromones):
        if iteration % 10 == 0:
            path, distance = best
            print(f"Iteration {iteration}: best path = {path}, distance = {distance}")
            print("Pheromone matrix:")
            for row in pheromones:
                print(row)

    # Run the algorithm
    colony.run(update_callback, stop_event)
