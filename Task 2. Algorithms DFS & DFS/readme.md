## Overview
This project visualizes an AI service architecture `networkx` and compares two fundamental graph traversal algorithms: **DFS (Depth-First Search)** and **BFS (Breadth-First Search)**. 

## 1. 🔴 DFS (Depth-First Search) — Left Graph

Logic: Iterative implementation based on a Stack.

Feature: The algorithm returns the full Trace (history of movements), not just the final path. This visualizes how the algorithm enters dead ends and performs backtracking.

Behavior:
The algorithm is specifically tuned (via neighbor sorting) to visit the dead-end branch Auth first.
It hits a dead end and returns to API.
It proceeds along the other branch towards Model.
It enters the Cache dead end, backtracks, and only then finds Data.

Result: 8 steps (demonstration of deep exploration).

## 2. 🟢 BFS (Breadth-First Search) — Right Graph

Logic: Iterative implementation based on a Queue (deque).

Feature: Guarantees finding the shortest path in an unweighted graph.

Behavior:
Explores the graph layer by layer.
While at API, it sees both Auth and LoadBalancer.
It selects the path through LoadBalancer as it leads to the goal via the shortest route, ignoring a deep dive into Auth.

## Result: 4 steps (optimal route).