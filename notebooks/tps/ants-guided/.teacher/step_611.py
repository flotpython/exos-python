import math
import random
import threading
import time

import flet as ft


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


def main(page: ft.Page):
    page.title = "Ant Colony Algorithm"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.padding = 20

    # Global variables to store the data
    nodes = []  # List of node positions (x, y)
    distances = []
    pheromones = []
    best_path = []
    iteration = 0
    running = False
    stop_event = threading.Event()

    # Input fields
    nodes_field = ft.TextField(label="Number of nodes", value="20", width=150)
    ants_field = ft.TextField(label="Number of ants", value="15", width=150)
    iterations_field = ft.TextField(label="Iterations", value="100", width=150)

    best_field = ft.TextField(label="Best ants", value="3", width=150)
    decay_field = ft.TextField(label="Evaporation", value="0.95", width=150)
    alpha_field = ft.TextField(label="Alpha", value="1", width=150)
    beta_field = ft.TextField(label="Beta", value="2", width=150)

    # Graph area
    graph_container = ft.Container(
        width=600,
        height=500,
        bgcolor="white",
        border=ft.Border.all(2, "black")
    )

    status_text = ft.Text("Ready", size=16, color="green")

    iteration_text = ft.Text("Iteration: 0", size=16)
    pheromone_text = ft.Text("Average pheromones: ", size=14)
    path_text = ft.Text("Best path: ", size=14)

    def generate_nodes():
        """Generate random positions for the nodes"""
        nonlocal nodes, distances, pheromones

        try:
            num_nodes = int(nodes_field.value)
        except ValueError:
            num_nodes = 20

        nodes = []
        for _ in range(num_nodes):
            x = random.uniform(50, 550)
            y = random.uniform(50, 450)
            nodes.append((x, y))

        def compute_distances():
            """Compute the distance matrix"""
            distances = []
            for i in range(len(nodes)):
                row = []
                for j in range(len(nodes)):
                    if i == j:
                        row.append(0)
                    else:
                        dx = nodes[i][0] - nodes[j][0]
                        dy = nodes[i][1] - nodes[j][1]
                        row.append(math.sqrt(dx*dx + dy*dy))
                distances.append(row)
            return distances

        distances = compute_distances()
        pheromones = [[1.0 for _ in range(len(nodes))] for _ in range(len(nodes))]

        draw_graph()

    def create_line(x1, y1, x2, y2, color, thickness):
        dx = x2 - x1
        dy = y2 - y1
        length = math.sqrt(dx*dx + dy*dy)
        angle = math.atan2(dy, dx)

        return ft.Container(
            width=length,
            height=thickness,
            bgcolor=color,
            left=x1,
            top=y1 - thickness / 2,
            rotate=ft.Rotate(
                angle=angle,
                alignment=ft.Alignment.CENTER_LEFT
            )
        )

    def draw_graph():
        """
        Draw the graph of cities with:
        - the edges weighted by the pheromones
        - the current best path in red
        - the numbered nodes (cities)
        """

        # List of shapes to display in the Stack
        shapes = []

        # ==========================
        # Draw the edges (pheromones)
        # ==========================
        if pheromones and len(pheromones) > 0:
            # Maximum pheromone value (for normalization)
            max_pheromone = max(max(row) for row in pheromones) if pheromones else 1

            # Loop over all pairs of nodes
            for i in range(len(nodes)):
                for j in range(i + 1, len(nodes)):
                    # Minimum threshold to avoid visual clutter
                    if pheromones[i][j] > 0.1:
                        # Opacity proportional to the amount of pheromone
                        opacity = min(1, pheromones[i][j] / max_pheromone)

                        # Thickness proportional to the pheromones
                        thickness = max(1, (pheromones[i][j] / max_pheromone) * 3)

                        # Create the line between the two nodes
                        line = create_line(
                            nodes[i][0], nodes[i][1],
                            nodes[j][0], nodes[j][1],
                            ft.Colors.with_opacity(opacity, ft.Colors.BLUE),
                            thickness
                        )
                        shapes.append(line)

        # ==========================
        # Draw the current best path
        # ==========================
        if best_path:
            n = len(best_path)
            for i in range(n):
                start_idx = best_path[i]
                end_idx = best_path[(i + 1) % n]

                # Safety check
                if start_idx < len(nodes) and end_idx < len(nodes):
                    line = create_line(
                        nodes[start_idx][0], nodes[start_idx][1],
                        nodes[end_idx][0], nodes[end_idx][1],
                        "red",   # Color of the best path
                        3        # Thicker line
                    )
                    shapes.append(line)

        # ==========================
        # Draw the nodes (cities)
        # ==========================
        for i, (x, y) in enumerate(nodes):
            shapes.append(
                ft.Container(
                    width=20,
                    height=20,
                    bgcolor="green",
                    border_radius=10,   # Circle
                    left=x - 10,
                    top=y - 10,
                    content=ft.Text(str(i), size=10, color="white"),
                    alignment=ft.alignment.Alignment(0, 0)
                )
            )

        # Update the graph container
        graph_container.content = ft.Stack(controls=shapes, width=600, height=500)
        page.update()

    def update_callback(iter_num, current_best_path, current_pheromones):
        """
        Callback called by the algorithm at each iteration
        to update the graphical interface.
        """
        nonlocal iteration, best_path, pheromones

        # Update the global variables
        iteration = iter_num
        best_path = current_best_path[0] if current_best_path else []
        pheromones = current_pheromones

        async def update_ui():
            # Display the iteration number
            iteration_text.value = f"Iteration: {iteration}"

            # Display the best path and its length
            if current_best_path:
                path_text.value = (
                    f"Best path: {best_path} "
                    f"(length: {current_best_path[1]:.2f})"
                )

            # Compute the average pheromone level
            avg = sum(sum(row) for row in pheromones) / (len(nodes) ** 2)
            pheromone_text.value = f"Average pheromones: {avg:.4f}"

            # Redraw the graph
            draw_graph()

        # Run asynchronously so the UI is not blocked
        page.run_task(update_ui)


    def start_algorithm(e):
        nonlocal running
        # Prevent starting twice
        if running:
            return

        running = True
        stop_event.clear()

        # Update the interface
        start_btn.disabled = True
        stop_btn.disabled = False
        status_text.value = "Running..."
        status_text.color = "orange"
        page.update()

        def run_ants():
            try:
                # Create the ant colony
                colony = AntColony(
                    distances,
                    int(ants_field.value),
                    int(best_field.value),
                    int(iterations_field.value),
                    float(decay_field.value),
                    float(alpha_field.value),
                    float(beta_field.value),
                )
            except ValueError:
                # Default values in case of invalid user input
                colony = AntColony(distances, 15, 3, 100, 0.95, 1, 2)

            # Start the algorithm
            colony.run(update_callback, stop_event)

            async def finalize():
                """
                Finalize the Ant Colony Optimization algorithm
                Called when the algorithm has finished its execution
                """
                nonlocal running
                running = False
                # Enable the "Start" button and disable the "Stop" button
                start_btn.disabled = False
                stop_btn.disabled = True
                # Update the status text
                # Keep "Stopped" or "Ready" if the run was interrupted
                if not stop_event.is_set():
                    status_text.value = "Done"
                    status_text.color = "green"

                page.update()

            page.run_task(finalize)

        # Run in a thread so the UI is not blocked
        threading.Thread(target=run_ants, daemon=True).start()

    def stop_algorithm(e):
        """
        Stop the running algorithm.
        Called when the "Stop" button is clicked.
        """
        # Set the stop event to signal the algorithm to stop
        stop_event.set()
        # Disable the "Stop" button and enable the "Start" button
        start_btn.disabled = False
        stop_btn.disabled = True
        # Update the status text
        status_text.value = "Stopped"
        status_text.color = "red"
        # Update the page
        page.update()


    def restart_graph(e):
        """
        Fully reset the graph and the interface.
        """
        nonlocal iteration, best_path, running

        running = False
        stop_event.set()

        # Reset the variables
        iteration = 0
        best_path = []

        # Reset the UI
        iteration_text.value = "Iteration: 0"
        path_text.value = "Best path: "
        pheromone_text.value = "Average pheromones: "
        status_text.value = "Ready"
        status_text.color = "green"

        # Disable the "Stop" button and enable the "Start" button
        start_btn.disabled = False
        stop_btn.disabled = True

        # Generate new nodes
        generate_nodes()

    # Button to generate the graph
    generate_btn = ft.Button(
        "Generate Graph",
        on_click=lambda e: generate_nodes()
    )

    # Buttons to control the algorithm
    start_btn = ft.Button("Start", on_click=start_algorithm)
    stop_btn = ft.Button("Stop", on_click=stop_algorithm, disabled=True)
    restart_btn = ft.Button("Restart", on_click=restart_graph)

    page.add(
        ft.Column([
            ft.Text("Algorithm parameters", size=20),
            ft.Row([nodes_field, ants_field, iterations_field]),
            ft.Row([best_field, decay_field, alpha_field, beta_field]),
            ft.Row([generate_btn, start_btn, stop_btn, restart_btn]),
            ft.Divider(),
            status_text,
            iteration_text,
            path_text,
            pheromone_text,
            graph_container
        ], scroll=ft.ScrollMode.AUTO, expand=True)
    )

    # Generate an initial graph
    generate_nodes()

if __name__ == "__main__":
    ft.run(main)
