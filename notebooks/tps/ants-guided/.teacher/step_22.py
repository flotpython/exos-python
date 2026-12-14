import flet as ft

def main(page: ft.Page):
    page.title = "Ant Colony Algorithm"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.padding = 20

    # Input fields for the parameters
    nodes_field = ft.TextField(label="Number of nodes", value="20", width=150)
    ants_field = ft.TextField(label="Number of ants", value="15", width=150)
    iterations_field = ft.TextField(label="Iterations", value="100", width=150)

    # Area where the graph is displayed
    graph_container = ft.Container(
        width=600,
        height=500,
        bgcolor="lightblue",
        border=ft.Border.all(2, "blue")
    )

    # Information texts
    status_text = ft.Text("Ready to start", size=16, color="green")

    page.add(
        ft.Column([
            ft.Text("Algorithm parameters", size=20, weight="bold"),
            ft.Row([nodes_field, ants_field, iterations_field]),
            ft.Divider(),
            status_text,
            graph_container
        ])
    )

if __name__ == "__main__":
    ft.run(main)
