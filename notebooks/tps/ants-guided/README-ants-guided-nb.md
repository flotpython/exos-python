---

short_title: fourmis - version guidée
author:
    name: Quentin Samudio
    email: quentin.samudio@minesparis.psl.eu
date: 2026/12/09
jupyter:
  jupytext:
    main_language: python
    text_representation:
      extension: .md
      format_name: markdown
---

# TP – Visualisation d’un algorithme de colonie de fourmis

<!-- markdownlint-disable MD033 -->

## Objectif du TP

L’objectif est de développer une application qui permet de visualiser l’algorithme de colonie de fourmis appliqué au problème du voyageur de commerce (TSP, Traveling Salesman Problem).

## Prérequis

- Python 3.10 ou supérieur installé
- Un éditeur de code (VS Code, PyCharm, ou autre)
- Connaissances de base en Python (boucles, fonctions, listes)

## Installation

Installez Flet depuis un terminal:

```bash
pip install flet
```

---

## Partie 1 – Le problème

### Le Problème du Voyageur de Commerce

Le problème consiste à trouver le circuit le plus court permettant de visiter chaque ville une seule fois, puis de revenir au point de départ.

### L'Algorithme de Colonie de Fourmis

Les fourmis déposent des phéromones sur les chemins qu’elles empruntent. Les chemins les plus courts sont parcourus plus rapidement et peuvent ainsi recevoir davantage de phéromones. Les autres fourmis ont alors tendance à les choisir.

**Principe de l'algorithme:**

1. Plusieurs "fourmis virtuelles" explorent des chemins aléatoires
2. Chaque fourmi dépose des phéromones sur son chemin
3. Les phéromones s'évaporent avec le temps (decay)
4. Les fourmis sont attirées par les chemins avec plus de phéromones
5. Progressivement, le meilleur chemin émerge

---

## Partie 2 – Construire l’interface

### Étape 2.1 — Structure de base avec Flet

**Objectif:** Créer une fenêtre avec un titre et un bouton de test.

**Travail demandé:**

1. Créez un fichier `ant_app.py`
2. Importez Flet: `import flet as ft`
3. Créez une fonction `main(page: ft.Page)` qui prend une page en paramètre
4. Configurez le titre de la page, le thème clair et un padding de 20
5. Ajoutez un titre "Algorithm Visualization" et un bouton "Click me"
6. Utilisez `page.add()` avec un `ft.Column()` pour organiser les éléments
7. À la fin du fichier, lancez l'application avec `ft.run(main)`

::::{admonition} Voir aussi
:class: note

[la doc d'introduction à flet](https://flet.dev/docs/getting-started/create-flet-app) et aussi [comment lancer une appli flet](https://flet.dev/docs/getting-started/running-app)
::::

::::{admonition} Indications
:class: dropdown tip

**Indications:**

- Pour configurer la page: `page.title = "..."`, `page.theme_mode = ft.ThemeMode.LIGHT`, `page.padding = 20`
- Pour créer un texte: `ft.Text("your text", size=24, weight="bold")`
- Pour créer un bouton: `ft.Button("label", on_click=lambda e: print("test"))`
- Pour organiser verticalement: `ft.Column([element1, element2])`
::::

::::{admonition} Correction
:class: dropdown danger

```python
import flet as ft

def main(page: ft.Page):
    page.title = "Ant Colony Algorithm"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.padding = 20

    # Add a title and a button
    title = ft.Text("Algorithm Visualization", size=24)
    test_button = ft.Button("Click me", on_click=lambda e: print("Button clicked!"))

    page.add(
        ft.Column([
            title,
            test_button
        ])
    )

if __name__ == "__main__":
    ft.run(main)
```
::::

::::{admonition} Capture d'écran
:class: dropdown caution

```{image} ./media/step-2.1.png
:height: 300px
```
::::

**Test:**

```bash
# works, but without hot reload
# i.e. you need to restart if you change the code later on
python ant_app.py

# better, with hot reload
flet run ant_app.py
```

Une fenêtre contenant le titre et le bouton doit s’afficher.

---

### Étape 2.2 — Ajouter des champs de paramètres

**Objectif:** Créer des champs pour configurer l'algorithme et une zone pour afficher le graphe.

**Travail demandé:**

1. Créez trois champs de saisie (`ft.TextField`) pour:
   - Nombre de nœuds (valeur par défaut: "20")
   - Nombre de fourmis (valeur par défaut: "15")
   - Nombre d'itérations (valeur par défaut: "100")
   - Chaque champ doit avoir une largeur de 150
2. Créez une zone graphique (`ft.Container`):
   - Largeur: 600, hauteur: 500
   - Fond bleu clair (`bgcolor="lightblue"`)
   - Bordure bleue de 2px
3. Ajoutez un texte de statut "Ready to start" en vert
4. Organisez tout avec un `ft.Column` contenant:
   - Un titre "Algorithm parameters"
   - Une ligne (`ft.Row`) avec les trois champs
   - Un séparateur (`ft.Divider()`)
   - Le texte de statut
   - La zone graphique

::::{admonition} Indications
:class: dropdown tip

**Indications:**

- TextField: `ft.TextField(label="...", value="...", width=150)`
- Container: `ft.Container(width=600, height=500, bgcolor="lightblue", border=ft.Border.all(2, "blue"))`
- Text coloré: `ft.Text("...", size=16, color="green")`
- Row pour aligner horizontalement: `ft.Row([champ1, champ2, champ3])`
::::

::::{admonition} Correction
:class: dropdown danger

```python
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
```
::::

::::{admonition} Capture d'écran
:class: dropdown caution

```{image} ./media/step-2.2.png
:height: 300px
```
::::

**Test:** vous devriez voir les champs de saisie et une zone bleue pour le graphe.

---

## Partie 3 – Générer et afficher le graphe

### Étape 3.1 — Créer des nœuds aléatoires

**Objectif:** Générer des positions aléatoires pour les villes et les afficher comme des cercles verts numérotés.

**Travail demandé:**

1. **Ajoutez les imports nécessaires**:
   - `import random` pour générer des positions aléatoires
   - `import math` pour les calculs de distance

2. **Créez une variable globale** `nodes = []` pour stocker les positions (x, y) des nœuds

3. **Fonction `generate_nodes()`**:
   - Récupérez le nombre de nœuds depuis `nodes_field.value` (utilisez `try/except` pour gérer les erreurs)
   - Pour chaque nœud, générez:
     - x entre 50 et 550 (pour laisser des marges)
     - y entre 50 et 450
   - Stockez les positions dans la liste `nodes`

4. **Fonction `draw_graph()`**:
   - Créez une liste `shapes = []`
   - Pour chaque nœud dans `nodes`:
     - Créez un `ft.Container` circulaire (20x20 pixels)
     - Utilisez `border_radius=10` pour faire un cercle
     - Positionnez-le avec `left=x-10, top=y-10` (pour centrer)
     - Ajoutez le numéro du nœud avec `content=ft.Text(...)`
     - Ajoutez-le à la liste `shapes`
   - Mettez à jour `graph_container.content` avec un `ft.Stack(controls=shapes, width=600, height=500)`
   - Appelez `page.update()`

5. **Ajoutez un bouton "Generate Graph"** qui appelle `generate_nodes()` au clic

6. **Générez un graphe initial** à la fin de la fonction `main()`

::::{admonition} Indications
:class: dropdown tip

**Indications:**

- Position aléatoire: `random.uniform(50, 550)`
- Container circulaire pour les noeuds:

```python
ft.Container(
    width=20, height=20,
    bgcolor="green",
    border_radius=10,
    left=x-10, top=y-10,
    content=ft.Text(str(i), size=10, color="white"),
    alignment=ft.alignment.Alignment(0, 0)
)
```

- Stack pour empiler des éléments: `ft.Stack(controls=[...], width=600, height=500)`
- Modifier le contenu du graphe pour fond blanc: `bgcolor="white"`

**Le mot-clé `nonlocal`:**

- Permet à une fonction imbriquée de **modifier** une variable de la fonction parente
- Sans `nonlocal`, Python créerait une nouvelle variable locale au lieu de modifier l'existante
- Exemple:

```python
def parent():
    counter = 0  # Variable of the parent function

    def increment():
        nonlocal counter  # We want to modify the parent's variable, not create a new one
        counter += 1

    increment()
    print(counter)  # Prints 1 (the parent's variable was modified)
```
::::

::::{admonition} Correction
:class: dropdown danger

```python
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

    def generate_nodes():
        """Generate random positions for the nodes"""
        nonlocal nodes
        try:
            num_nodes = int(nodes_field.value)
        except ValueError:
            num_nodes = 20

        nodes = []
        for _ in range(num_nodes):
            x = random.uniform(50, 550)  # 50px margins
            y = random.uniform(50, 450)
            nodes.append((x, y))

        print(f"{len(nodes)} nodes generated")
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
```
::::

::::{admonition} Capture d'écran
:class: dropdown caution

```{image} ./media/step-3.1.png
:height: 300px
```
::::

**Testez**: cliquez sur "Generate Graph" pour voir apparaître des points verts numérotés à des positions différentes!

---

## Partie 4 – Calculer les distances

### Étape 4.1 — Matrice de distances

**Objectif:** Calculer la distance entre chaque paire de nœuds.

**Rappel mathématique:** La distance euclidienne entre deux points (x₁, y₁) et (x₂, y₂) est:

```math
distance = \sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2}
```

**Travail demandé:**

1. **Créez une fonction `compute_distances()`** qui:
   - Crée une matrice (liste de listes) de taille n×n (où n = nombre de nœuds)
   - Pour chaque paire de nœuds (i, j):
     - Si i == j: distance = 0 (distance d'un nœud à lui-même)
     - Sinon: calcule la distance euclidienne entre nodes[i] et nodes[j]
   - Retourne la matrice complète

2. **Modifiez `generate_nodes()`** pour:
   - Appeler `compute_distances()` après avoir généré les nœuds
   - Afficher un message de test (ex: distance entre nœud 0 et 1)

::::{admonition} Indications
:class: dropdown tip

**Indications:**

- Créer une matrice vide: `distances = []`
- Pour chaque ligne: `row = []` puis `distances.append(row)`
- Distance euclidienne: `math.sqrt(dx*dx + dy*dy)` où `dx = x2 - x1` et `dy = y2 - y1`
- Accéder aux coordonnées: `nodes[i][0]` pour x, `nodes[i][1]` pour y

**Structure de la boucle:**

```python
for i in range(len(nodes)):
    row = []
    for j in range(len(nodes)):
        # Compute the distance between i and j
        # Append it to row
    distances.append(row)
```
::::

::::{admonition} Correction
:class: dropdown danger

```python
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
```

Modification de `generate_nodes()`:

```python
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
```
::::

::::{admonition} Capture d'écran
:class: dropdown caution

```{image} ./media/step-4.1.png
:width: 500px
```
::::

---

## Partie 5 – Implémenter l’algorithme de colonie de fourmis

### Créer la classe AntColony

**Objectif:** Implémenter l'algorithme qui trouve le meilleur chemin.

**Ce que vous devez comprendre:**

L'algorithme utilise deux facteurs pour choisir le prochain nœud:

- **Phéromones**  (α = alpha): l'historique des bons chemins
- **Heuristique** (β = beta): préférence pour les nœuds proches

**Probabilité** $= \frac{\text{phéromone}^{\alpha}}{\text{distance}^{\beta}}$

**Travail demandé:**

Créez une classe `AntColony` au début de votre fichier (après les imports) avec:

### Étape 5.1 — `__init__()`

```python
def __init__(self, distances, n_ants, n_best, n_iterations, decay, alpha=1, beta=2):
    """
    Initialize the ant colony.

    Parameters:
    - distances: matrix of distances between cities, e.g. distances[i][j] is the distance between city i and city j
    - n_ants: number of ants per iteration
    - n_best: number of best paths that deposit pheromones
    - n_iterations: number of iterations of the algorithm
    - decay: pheromone evaporation rate (between 0 and 1)
    - alpha: weight of the pheromones (α)
    - beta: weight of the heuristic (β)
    """
```

- Stocke l’ensemble des paramètres de l’algorithme
- Initialise:
  - la matrice des distances
  - la matrice des phéromones (valeur initiale: `1.0` partout)
- Définit les paramètres ACO:
  - nombre de fourmis
  - nombre de meilleurs chemins
  - nombre d’itérations
  - facteur d’évaporation
  - coefficients `alpha` (phéromones) et `beta` (heuristique)
- Initialise:
  - `best_path` à `None`
  - `best_distance` à l’infini

---

### 5.2 — `compute_path_distance()`

```python
def compute_path_distance(self, path):
    """
    Compute the total distance of a path.

    Parameters
    ----------
    path: list
        A list of indices representing a path.

    Returns
    -------
    float
        The total distance of the path.
    """
```

- Prend en entrée un chemin (liste d’indices de villes)
- Calcule la somme des distances entre chaque paire de villes consécutives
- Ajoute la distance du retour, de la dernière ville à la première: le circuit est fermé
- Retourne la distance totale du chemin

---

### 5.3 — `generate_all_paths()`

```python
def generate_all_paths(self):
    """
    Generate all paths using the ant colony optimization algorithm.
    Specifically, each ant will generate its own path starting from a random node.

    Returns
    -------
    list
        A list of tuples, one per ant, where each tuple holds a path and its total distance.
    """
```

- Génère un chemin pour chaque fourmi:
  - chaque fourmi construit son chemin pas à pas
  - les choix sont guidés par les phéromones et l’heuristique
- Calcule la distance associée à chaque chemin
- Retourne une liste de tuples:

```text
[(path_1, distance_1), (path_2, distance_2), ...]
````

Détail de la logique interne

- Au démarrage

  - Choisit une ville de départ aléatoire
  - Initialise la liste des villes visitées

- Tant que toutes les villes ne sont pas visitées

  - Calcule les probabilités de déplacement, avec [`compute_move_probabilities()`](#ants-guided-move-probabilities) (étape 5.4)
  - Sélectionne la prochaine ville, avec [`choose_next_city()`](#ants-guided-next-city) (étape 5.5)
  - Ajoute la ville au chemin

---

(ants-guided-move-probabilities)=
### 5.4 — `compute_move_probabilities()`

```python
def compute_move_probabilities(self, path):
    """
    Compute the probability of moving to each city, given the current path.

    Parameters
    ----------
    path: list
        A list of indices representing a path.

    Returns
    -------
    list
        A list of probabilities, one for moving to each city given the current path.
    """
```

- Se base sur la dernière ville du chemin
- Pour chaque ville:

  - probabilité = `0` si la ville est déjà visitée
  - sinon:

    $\frac{\text{phéromone}^{\alpha}}{\text{distance}^{\beta}}$

- Normalise les probabilités (division par la somme totale)
- Retourne la liste des probabilités

---

(ants-guided-next-city)=
### 5.5 — `choose_next_city()`

```python
def choose_next_city(self, probabilities):
    """
    Choose the next city according to the given probabilities.

    Parameters
    ----------
    probabilities: list
        A list of probabilities, one for moving to each city.

    Returns
    -------
    int
        The index of the city chosen as the next city.
    """
```

- Effectue un tirage aléatoire pondéré
- Sélectionne une ville en fonction des probabilités calculées
- Retourne l’indice de la ville choisie

---

### 5.6 — `deposit_pheromones()`

```python
def deposit_pheromones(self, all_paths):
    """
    Deposit pheromones on the best paths.

    Parameters
    ----------
    all_paths: list
        A list of tuples, where each tuple holds a path and its total distance.

    Returns
    -------
    None
    """
```

- Trie les chemins par distance croissante
- Sélectionne les `n_best` chemins
- Pour chaque arête de ces chemins (y compris le retour de la dernière ville à la première):

  - ajoute une quantité de phéromones égale à `Q / path_distance`, avec `Q = 100`
  - fait ce dépôt dans les deux sens: la route est la même à l'aller et au retour

::::{admonition} Pourquoi `Q`?
:class: dropdown tip

Les distances valent environ 2000 pixels: avec `1 / path_distance`, une fourmi déposerait environ 0.0005, soit cent fois moins que ce qui s'évapore au début (5% de 1.0). Toutes les arêtes s'effaceraient au même rythme et les fourmis n'apprendraient presque rien. La quantité déposée doit être du même ordre de grandeur que la quantité évaporée.
::::

---

### 5.7 — `evaporate_pheromones()`

```python
def evaporate_pheromones(self):
    """
    Evaporate the pheromones according to the decay rate.

    Returns
    -------
    None
    """
```

- Applique l’évaporation sur toute la matrice:

  ```text
  pheromone[i][j] *= decay
  ```

---

### 5.8 — `run()`

```python
def run(self, update_callback, stop_event):
    """
    Run the ant colony optimization algorithm.

    Parameters
    ----------
    update_callback: callable
        A callback function called after each iteration.
        It must take three parameters: the current iteration,
        a tuple (best_path, best_distance), and the pheromone matrix.
    stop_event: threading.Event
        An event to set in order to stop the algorithm.

    Returns
    -------
    None
    """
```

- Pour chaque itération:

  - génère les chemins de toutes les fourmis
  - identifie le meilleur chemin de l’itération
  - met à jour le meilleur chemin global
  - dépose les phéromones
  - applique l’évaporation
  - appelle le callback de mise à jour (si fourni)
- S’arrête si l’événement d’arrêt est déclenché

À la fin:

- conserve le meilleur chemin trouvé et sa distance

::::{admonition} Indications sur la structure
:class: dropdown tip

**Structure de base:**

```python
import random
import time
import threading

class AntColony:
    def __init__(self, distances: list, n_ants: int, n_best: int, n_iterations: int, decay: float, alpha: float = 1, beta: float = 2):
        """
        Initialize the ant colony.

        Parameters:
        - distances: matrix of distances between cities, e.g. distances[i][j] is the distance between city i and city j
        - n_ants: number of ants per iteration
        - n_best: number of best paths that deposit pheromones
        - n_iterations: number of iterations of the algorithm
        - decay: pheromone evaporation rate (between 0 and 1)
        - alpha: weight of the pheromones (α)
        - beta: weight of the heuristic (β)
        """
        self.distances = distances
        self.pheromones = [[1.0 for _ in range(len(distances))] for _ in range(len(distances))]
        self.n_ants = n_ants
        self.n_best = n_best
        self.n_iterations = n_iterations
        self.decay = decay
        self.alpha = alpha
        self.beta = beta

        # List of all city indices, e.g. 0, 1, 2, ..., n-1
        self.all_indices = range(len(distances))

        # Variables to store the best path and the best distance
        self.best_path = None
        self.best_distance = float('inf')

    def run(self, update_callback, stop_event):
        """
        Run the ant colony optimization algorithm.

        Parameters
        ----------
        update_callback: callable
            A callback function called after each iteration.
            It must take three parameters: the current iteration,
            a tuple (best_path, best_distance), and the pheromone matrix.
        stop_event: threading.Event
            An event to set in order to stop the algorithm.

        Returns
        -------
        None
        """
        pass

    def compute_path_distance(self, path):
        """
        Compute the total distance of a path.

        Parameters
        ----------
        path: list
            A list of indices representing a path.

        Returns
        -------
        float
            The total distance of the path.
        """
        pass

    def generate_all_paths(self):
        """
        Generate all paths using the ant colony optimization algorithm.
        Specifically, each ant will generate its own path starting from a random node.

        Returns
        -------
        list
            A list of tuples, one per ant, where each tuple holds a path and its total distance.
        """
        pass

    def compute_move_probabilities(self, path):
        """
        Compute the probability of moving to each city, given the current path.

        Parameters
        ----------
        path: list
            A list of indices representing a path.

        Returns
        -------
        list
            A list of probabilities, one for moving to each city given the current path.
        """
        pass

    def choose_next_city(self, probabilities):
        """
        Choose the next city according to the given probabilities.

        Parameters
        ----------
        probabilities: list
            A list of probabilities, one for moving to each city.

        Returns
        -------
        int
            The index of the city chosen as the next city.
        """
        pass

    def deposit_pheromones(self, all_paths):
        """
        Deposit pheromones on the best paths.

        Parameters
        ----------
        all_paths: list
            A list of tuples, where each tuple holds a path and its total distance.

        Returns
        -------
        None
        """
        pass

    def evaporate_pheromones(self):
        """
        Evaporate the pheromones according to the decay rate.

        Returns
        -------
        None
        """
        pass

if __name__ == "__main__":
    distances = [
        [0, 2, 9, 10],
        [1, 0, 6, 4],
        [15, 7, 0, 8],
        [6, 3, 12, 0]
    ]
    # Create an ant colony instance
    colony = AntColony(distances, n_ants=3, n_best=5, n_iterations=100, decay=0.95, alpha=1, beta=2)

    def update_callback(iteration, best, pheromones):
        """
        Callback function called after each iteration.

        Parameters
        ----------
        iteration: int
            The current iteration.
        best: tuple
            The best path found so far, and its distance.
        pheromones: list
            The pheromone matrix.

        Returns
        -------
        None
        """
        path, distance = best
        if iteration % 10 == 0:
            print(f"Iteration {iteration}: best path {path} with distance {distance}")
            print("Pheromone matrix:")
            for row in pheromones:
                print(row)

    # Create a stop event
    stop_event = threading.Event()
    # Run the algorithm in the main thread for this example
    colony.run(update_callback, stop_event)
    # Best path found
    print(f"Best path found: {colony.best_path} with a distance of {colony.best_distance}")
```
::::

::::{admonition} Correction
:class: dropdown danger

```python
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

```
::::

::::{admonition} Capture d'écran
:class: dropdown caution

```{image} ./media/step-5.8.png
:width: 500px
```
::::

---

## Partie 6 – Relier l’algorithme à l’interface Flet

### Objectif

Maintenant que l’algorithme de colonie de fourmis est implémenté, cette partie consiste à le connecter ensemble avec l'application flet:

- exécuter l’algorithme sans bloquer l’interface
- visualiser les phéromones en temps réel
- permettre à l’utilisateur de démarrer, arrêter et redémarrer l’algorithme

---

### Concepts clés à comprendre

- L’algorithme s’exécute dans **un thread séparé**
- L’interface Flet reste dans le **thread principal**
- La synchronisation est assurée via `threading.Event`
- Les mises à jour UI se font avec `page.run_task()`

::::{admonition} Voir aussi : `threading.Event`
:class: dropdown note

Un `Event` est un drapeau partagé entre threads: il est baissé à sa création, un thread le lève, un autre le consulte.

- `set()` lève le drapeau
- `clear()` le baisse
- `is_set()` indique s'il est levé

```python
import threading
import time

stop_event = threading.Event()

def work():
    while not stop_event.is_set():
        print("working...")
        time.sleep(0.5)
    print("stopped")

thread = threading.Thread(target=work)
thread.start()
time.sleep(2)      # the main program does something else
stop_event.set()   # ask the thread to stop
thread.join()      # wait until it is done
```

Pour en savoir plus: [les objets Event dans la documentation Python](https://docs.python.org/fr/3/library/threading.html#event-objects)
::::

::::{admonition} Voir aussi : `page.run_task()`
:class: dropdown note

L’interface est gérée par le thread principal: depuis un autre thread, il ne faut pas appeler `page.update()` directement. On demande plutôt au thread principal de le faire, avec `page.run_task()`:

- on lui passe une fonction déclarée avec `async def`
- on passe la fonction elle-même, sans l'appeler: `page.run_task(refresh)` et non `page.run_task(refresh())`

```python
import threading
import time

import flet as ft

def main(page: ft.Page):
    status = ft.Text("Working...")

    async def refresh():
        page.update()

    def work():
        time.sleep(2)            # a long computation
        status.value = "Done!"
        page.run_task(refresh)   # ask the main thread to update the page

    page.add(status)
    threading.Thread(target=work).start()

ft.run(main)
```

Pour en savoir plus, dans la documentation Flet: [les tâches de fond](https://flet.dev/docs/cookbook/async-apps/#background-tasks) et [les threads](https://flet.dev/docs/cookbook/async-apps/#threading)
::::

---

### Étape 6.1 — Imports nécessaires

Ajoutez (ou vérifiez) les imports suivants en haut du fichier:

```python
import math
import random
import threading
import time

import flet as ft
```

### Étape 6.2 — Variables globales de l’algorithme

Stocker l’état de l’algorithme afin qu’il puisse être:

- lu par l’interface
- modifié par le thread de calcul

À retenir:
Ces variables sont définies dans `main()` juste après `nodes = []` et modifiées via `nonlocal` dans les fonctions internes.

```python
distances = []
pheromones = []
best_path = []
iteration = 0
running = False
stop_event = threading.Event()
```

### Étape 6.3 — Champs de paramètres supplémentaires

On veut que l’utilisateur puisse modifier les paramètres de l’algorithme depuis l’interface.

À retenir:

- `TextField` est un composant contrôlé: on lit sa valeur via `.value`
- Les valeurs sont toujours des chaînes de caractères → conversion nécessaire

```python
best_field = ft.TextField(label="Best ants", value="3", width=150)
decay_field = ft.TextField(label="Evaporation", value="0.95", width=150)
alpha_field = ft.TextField(label="Alpha", value="1", width=150)
beta_field = ft.TextField(label="Beta", value="2", width=150)
```

### Étape 6.4 — Textes d’information

Afficher en temps réel:

- l’itération actuelle
- l’état des phéromones
- le meilleur chemin trouvé

À retenir:

- Modifier un texte se fait via `text.value`
- L’affichage est mis à jour avec `page.update()`

Ajoutez après status_text:

```python
iteration_text = ft.Text("Iteration: 0", size=16)
pheromone_text = ft.Text("Average pheromones: ", size=14)
path_text = ft.Text("Best path: ", size=14)
```

### Étape 6.5 — Initialisation des phéromones

On va juste initialiser les pheromones ici pour afficher le graphe avant le lancement de l’algorithme.

```python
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
```

### Étape 6.6 — Affichage des arêtes sur le graphique

Ici on dessine une arête entre deux nœuds. On fait une fonction générale pour
pouvoir l'utiliser, soit pour voir les le graphes en entiers, soit pour tracer
des chemins avec une autres couleurs.

À retenir:

- Flet n’a pas de composant `Line` donc, on simule une ligne avec un Container très fin + rotation
- `atan2(dy, dx)` calcule automatiquement le bon angle

```python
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
```

### Étape 6.7 — Dessin du graphe et des phéromones

Cette fonction est responsable de la visualisation:

- des nœuds du graphe (villes)
- des arêtes pondérées par les phéromones
- du meilleur chemin courant trouvé par la colonie de fourmis

Plus une arête contient de phéromones, plus elle est épaisse et opaque.

```python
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
```

### Étape 6.8 — Callback de mise à jour

Cette fonction est appelée à chaque itération de l’algorithme:

- elle met à jour l’itération courante
- affiche le meilleur chemin
- met à jour la visualisation et les statistiques

```python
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

```

### Étape 6.9 — Démarrage de l’algorithme

Il nous reste à coder ce que font les boutons de l'application dans les étapes 6.9 et 6.10.  
On rappelle la syntaxe des Button est:

```python
button = ft.Button("Title", on_click=on_click_function,disabled=not is_enabled)
```

Cette fonction:

- récupère les paramètres utilisateur
- lance l’algorithme dans un thread séparé
- évite le blocage de l’interface graphique

::::{admonition} Commenter ce code pour le comprendre
:class: dropdown note

```python
    def start_algorithm(e):
        nonlocal running
        if running:
            return
        running = True
        stop_event.clear()
        start_btn.disabled = True
        stop_btn.disabled = False
        status_text.value = "Running..."
        status_text.color = "orange"
        page.update()
        def run_ants():
            try:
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
                colony = AntColony(distances, 15, 3, 100, 0.95, 1, 2)
            colony.run(update_callback, stop_event)
            async def finalize():
                nonlocal running
                running = False
                start_btn.disabled = False
                stop_btn.disabled = True
                # Keep "Stopped" or "Ready" if the run was interrupted
                if not stop_event.is_set():
                    status_text.value = "Done"
                    status_text.color = "green"
                page.update()
            page.run_task(finalize)
        threading.Thread(target=run_ants, daemon=True).start()
```
::::

::::{admonition} Correction
:class: dropdown danger

```python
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
```
::::

::::{admonition} Capture d'écran
:class: dropdown caution

```{image} ./media/step-6.9.png
:height: 300px
```
::::

### Étape 6.10 — Arrêt et redémarrage

Permet:

- d’arrêter proprement l’algorithme
- de réinitialiser le graphe et l’interface
- de relancer une nouvelle simulation

::::{admonition} Commenter ce code pour le comprendre
:class: dropdown note

```python
    def stop_algorithm(e):
        stop_event.set()
        start_btn.disabled = False
        stop_btn.disabled = True
        status_text.value = "Stopped"
        status_text.color = "red"
        page.update()


    def restart_graph(e):
        nonlocal iteration, best_path, running
        running = False
        stop_event.set()
        iteration = 0
        best_path = []
        iteration_text.value = "Iteration: 0"
        path_text.value = "Best path: "
        pheromone_text.value = "Average pheromones: "
        status_text.value = "Ready"
        status_text.color = "green"
        start_btn.disabled = False
        stop_btn.disabled = True
        generate_nodes()
```
::::

::::{admonition} Correction
:class: dropdown danger

```python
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
```
::::

::::{admonition} Capture d'écran
:class: dropdown caution

```{image} ./media/step-6.10.png
:height: 300px
```
::::

### Étape 6.11 — Assembler l’interface

Il reste à créer les boutons, puis à placer tous les éléments dans la page.

**Travail demandé:**

1. À la fin de la fonction `main()`, créez trois boutons:
   - "Start", qui appelle `start_algorithm`
   - "Stop", qui appelle `stop_algorithm`, désactivé au départ
   - "Restart", qui appelle `restart_graph`
2. Remplacez l'appel à `page.add()` pour afficher, de haut en bas:
   - le titre
   - les champs de paramètres, sur deux lignes
   - les quatre boutons sur une même ligne
   - un séparateur
   - les textes d'information
   - la zone graphique
3. Terminez en appelant `generate_nodes()` pour afficher un graphe initial

::::{admonition} Indications
:class: dropdown tip

**Indications:**

- Passez directement la fonction à `on_click`, sans l'appeler: `on_click=start_algorithm`
- Un bouton désactivé se crée avec `disabled=True`
- Si la fenêtre est trop petite, rendez la colonne défilable: `ft.Column([...], scroll=ft.ScrollMode.AUTO, expand=True)`
::::

::::{admonition} Correction
:class: dropdown danger

```python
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
```
::::

::::{admonition} Capture d'écran
:class: dropdown caution

```{image} ./media/step-6.11.png
:height: 300px
```
::::

**Test:** cliquez sur "Start". Le meilleur chemin apparaît en rouge et évolue au fil des itérations.

---

::::{admonition} Pour les rapides
:class: dropdown note

Pour séparer l’interface de la logique de calcul, vous pouvez déplacer la classe `AntColony` dans un fichier `ant_colony.py`, avec les imports dont elle a besoin (`random`, `time`, `threading`), puis l’importer depuis votre programme principal:

```python
from ant_colony import AntColony
```
::::

### Étape 6.12 — Construire et distribuer l’application avec Flet (à réaliser si le temps le permet ou en autonomie)

Vous disposez maintenant d’une application complète. Vous pouvez poursuivre le travail en préparant une version distribuable de l’application.
