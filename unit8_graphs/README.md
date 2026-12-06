# Unit 8 Discussion: Breadth-First Search (BFS)

## Overview

This assignment explores graph traversal using Breadth-First Search (BFS).

## Learning Objectives

- Represent graphs using adjacency lists
- Implement BFS
- Use queues in graph traversal
- Analyze graph traversal behavior

## Requirements

1. Create a graph.
2. Perform BFS traversal.
3. Add nodes or edges.
4. Demonstrate edge cases.
5. Analyze BFS behavior.
6. Create a real-world graph example.


## Discussion Board Reflection

After completing the programming assignment, add this reflection to your initial discussion post in LEO.

Your reflection should be approximately 150–200 words and address the following questions:

1. What concepts or skills did you learn while completing this assignment?
2. What challenges did you encounter, and how did you overcome them?
3. Compare BFS and DFS conceptually and describe real-world applications and use cases.

For the Graph creation I made a airport connection graph using each airport as the node and the direct flight connections between as the edge. I, then used Python's deque to create a queue for BFS. This ment that the first airport added to the queue would be the first to be explored which allows the algorithm to visit each airport by its correct level order.

Next I used a set called visited to keep track of all the airports that have been visited or explored to prevent the algorithm from exploring the same airport multiple times. 

Later I added an additional connection using Miami to Atlanta and this showed how adding more to the graph could change the BFS traversal order as well.

I put two different edge cases. The first one I started from a different starting airport where I chose Chicago as my starting rather than Atlanta. For my 2nd edge case I tried to test a graph where some of the airports weren't connected to test if the code would run into an error or continue on. BFS only went through what was connected from the start and ended once it got to the disconnect area.