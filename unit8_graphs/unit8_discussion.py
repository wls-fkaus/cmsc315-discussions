"""
===========================================================
UNIT 8 DISCUSSION: BREADTH-FIRST SEARCH (BFS)
===========================================================

STUDENT INSTRUCTIONS:

This assignment is designed to help you understand how graphs
are traversed using Breadth-First Search (BFS) and how this
applies to real-world systems (e.g., networks, routes,
social connections).

===========================================================
"""

from collections import deque


def bfs(graph, start):
    """
    TODO (Student):
    Implement Breadth-First Search (BFS).

    Requirements:
    - Use a queue to manage traversal order.
    - Track visited nodes to prevent revisiting nodes.
    - Visit nodes level by level.
    - Return the order in which nodes were visited.

    Add comments explaining:
    - Why a queue is used.
    - Why neighbors are added to the queue.
    - How BFS differs from depth-first traversal.
    """

    """Queue is used for when you want to follow the rule of first in first out.
    Which would allow BFS here to visit airports in the order they are discovered.
    A visited set would prevent visitng the same one again.
    BFS explores nearby connections one by one while DFS will explore one path as much as possible first."""

    #If starting airport exist first
    if start not in graph:
        return []
    visited = set()
    queue = deque()
    traversal_order = []

    #Add the starting airport to queue
    visited.add(start)
    queue.append(start)

    while queue:
        #remove first airport
        current = queue.popleft()

        #record visited airports
        traversal_order.append(current)

        #check all direct flight  connections
        for neighbor in graph[current]:

            #if not visited add!
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    return traversal_order


def main():
    print("=== UNIT 8: BREADTH-FIRST SEARCH ===")

    # ===============================
    # TODO (Student): CREATE A GRAPH
    # ===============================
    #
    # Requirements:
    # 1. Create a graph using an adjacency list.
    # 2. Include at least 6 nodes.
    # 3. Include multiple connections between nodes.
    # 4. Clearly display the graph structure.
    # 5. Use comments to explain what the nodes and edges represent.

    print("\n=== GRAPH STRUCTURE ===")
    print("TODO: Create and display a graph.")
    #node: airport, edge: dirrect flight route

    graph = {
        "Atlanta": ["Chicago", "Dallas"], "Chicago": ["Atlanta", "New York", "Denver"],
        "Dallas": ["Atlanta", "Los Angeles"], "New York": ["Chicago", "Boston"],
        "Denver": ["Chicago", "Los Angeles"], "Los Angeles": ["Dallas", "Denver", "Seattle"], 
        "Boston": ["New York"], "Seattle": ["Los Angeles"]
    }

        #Show all airports and connections
    for airport in graph:
        print(airport, "->", graph[airport])

    # ===============================
    # TODO (Student): BFS TRAVERSAL
    # ===============================
    #
    # Requirements:
    # 1. Select a starting node.
    # 2. Perform BFS traversal.
    # 3. Display the traversal order.
    # 4. Use comments to explain how BFS visits nodes level by level.
    # 5. Add at least one additional node or edge
    #    and demonstrate the updated traversal.

    print("\n=== BFS TRAVERSAL ===")
    print("TODO: Perform and explain BFS traversal.")

    start_airport = "Atlanta"

    result = bfs(graph, start_airport)

    print("Starting Airport:", start_airport)
    print("Airport Traversal Order:", result)

    #BFS will explore each level from atlanta to chicago, dallas to new york, denver, lost angeles and so on.

    print("\nBFS explores nearby airports before")
    print("moving to airports farther away.")

    #additional airport
    print("\n=== UPDATED FLIGHT CONNECTIONS ===")
    #New airport and direct route
    graph["Miami"] = ["Atlanta"]
    graph["Atlanta"].append("Miami")

    for airport in graph:
        print(airport, "->", graph[airport])

    updated_result = bfs(graph, start_airport)
    print("\nUpdated BFS Traversal:")
    print(updated_result)

    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Start from a different node
    # - Use a disconnected graph
    # - Handle a missing start node safely
    # - Graph containing only one node
    # - Empty graph
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASE TESTS ===")
    print("TODO: Demonstrate and explain edge cases.")

    #first edge case - different starting point
    print("\nEdge Case 1: Diffrent Starting Airport")
    result = bfs(graph, "Chicago")

    print("Starting Airport: Chicago")
    print("Traversal Order:", result)

    #BFS should start at Chicago and explore through each connected airports 

    #Edge case two - disconnected airports
    print("\nEdge Case 2: Disconnected Airports")

    disconnected_graph = {
        "Atlanta": ["Chicago"], "Chicago": ["Atlanta"], 
        "Tokyo": ["Seoul"], "Seoul": ["Tokyo"]
    }

    result = bfs(disconnected_graph, "Atlanta")
    print("Starting Airport: Atlanta")
    print("Traversal Order:", result)

    #Tokyo and Seoul won't be visited because it doesn't connect to chicago or atlanta from the previous flights



if __name__ == "__main__":
    main()