import flet as ft
import random
import math

def main(page: ft.Page):
    page.title = "Ant Colony Algorithm"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.padding = 20

    # Global variables to store the data
    nodes = []  # List of node positions (x, y)

    # Input fields
    nodes_field = ft.TextField(label="Number of nodes", value="20", width=150)
    ants_field = ft.TextField(label="Number of ants", value="15", width=150)
    iterations_field = ft.TextField(label="Iterations", value="100", width=150)

    # Graph area
    graph_container = ft.Container(
        width=600,
        height=500,
        bgcolor="white",
        border=ft.Border.all(2, "black")
    )

    status_text = ft.Text("Ready", size=16, color="green")

    def compute_distances():
        """Compute the matrix of distances between all nodes"""
        distances = []
        for i in range(len(nodes)):
            row = []
            for j in range(len(nodes)):
                if i == j:
                    row.append(0)
                else:
                    # Euclidean distance
                    dx = nodes[i][0] - nodes[j][0]
                    dy = nodes[i][1] - nodes[j][1]
                    distance = math.sqrt(dx * dx + dy * dy)
                    row.append(distance)
            distances.append(row)
        return distances

    def generate_nodes():
        nonlocal nodes
        try:
            num_nodes = int(nodes_field.value)
        except ValueError:
            num_nodes = 20

        nodes = []
        for _ in range(num_nodes):
            x = random.uniform(50, 550)
            y = random.uniform(50, 450)
            nodes.append((x, y))

        distances = compute_distances()
        print(f"{len(nodes)} nodes generated")
        print(f"Distance between nodes 0 and 1: {distances[0][1]:.2f}")

        draw_graph()

    def draw_graph():
        """Draw the nodes on the graph"""
        shapes = []

        # Draw each node as a green circle
        for i, (x, y) in enumerate(nodes):
            circle = ft.Container(
                width=20,
                height=20,
                bgcolor="green",
                border_radius=10,
                left=x - 10,  # Center the circle
                top=y - 10,
                content=ft.Text(str(i), size=10, color="white"),
                alignment=ft.alignment.Alignment(0, 0)
            )
            shapes.append(circle)

        # Update the container with a Stack (layered controls)
        graph_container.content = ft.Stack(
            controls=shapes,
            width=600,
            height=500
        )
        page.update()

    # Button to generate the graph
    generate_btn = ft.Button(
        "Generate Graph",
        on_click=lambda e: generate_nodes()
    )

    page.add(
        ft.Column([
            ft.Text("Algorithm parameters", size=20),
            ft.Row([nodes_field, ants_field, iterations_field]),
            generate_btn,
            ft.Divider(),
            status_text,
            graph_container
        ])
    )

    # Generate an initial graph
    generate_nodes()

if __name__ == "__main__":
    ft.run(main)
