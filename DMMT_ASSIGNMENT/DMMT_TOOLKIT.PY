

from collections import deque



# TASK 1: BINARY SEARCH TREE (BST)


class BSTNode:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    # Insert
    def insert(self, key):
        self.root = self._insert(self.root, key)

    def _insert(self, node, key):
        if node is None:
            return BSTNode(key)

        if key < node.key:
            node.left = self._insert(node.left, key)
        elif key > node.key:
            node.right = self._insert(node.right, key)

        return node

    # Search
    def search(self, key):
        return self._search(self.root, key)

    def _search(self, node, key):
        if node is None:
            return False

        if node.key == key:
            return True

        if key < node.key:
            return self._search(node.left, key)
        return self._search(node.right, key)

    # Inorder Traversal
    def inorder_traversal(self):
        result = []
        self._inorder(self.root, result)
        return result

    def _inorder(self, node, result):
        if node:
            self._inorder(node.left, result)
            result.append(node.key)
            self._inorder(node.right, result)

    # Delete
    def delete(self, key):
        self.root = self._delete(self.root, key)

    def _delete(self, node, key):
        if node is None:
            return node

        if key < node.key:
            node.left = self._delete(node.left, key)

        elif key > node.key:
            node.right = self._delete(node.right, key)

        else:
            # Case 1: No child
            if node.left is None and node.right is None:
                return None

            # Case 2: One child
            elif node.left is None:
                return node.right

            elif node.right is None:
                return node.left

            # Case 3: Two children
            temp = self._min_value_node(node.right)
            node.key = temp.key
            node.right = self._delete(node.right, temp.key)

        return node

    def _min_value_node(self, node):
        current = node
        while current.left:
            current = current.left
        return current



# TASK 2: GRAPH (Adjacency List + BFS + DFS)


class Graph:
    def __init__(self):
        self.graph = {}

    def add_edge(self, u, v, w):
        if u not in self.graph:
            self.graph[u] = []
        self.graph[u].append((v, w))

        if v not in self.graph:
            self.graph[v] = []

    def print_graph(self):
        print("\nAdjacency List:")
        for node in self.graph:
            print(f"{node} -> {self.graph[node]}")

    # BFS
    def bfs(self, start):
        visited = set()
        queue = deque([start])
        visited.add(start)

        traversal = []

        while queue:
            node = queue.popleft()
            traversal.append(node)

            for neighbor, weight in self.graph[node]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)

        return traversal

    # DFS
    def dfs(self, start):
        visited = set()
        traversal = []
        self._dfs_recursive(start, visited, traversal)
        return traversal

    def _dfs_recursive(self, node, visited, traversal):
        visited.add(node)
        traversal.append(node)

        for neighbor, weight in self.graph[node]:
            if neighbor not in visited:
                self._dfs_recursive(neighbor, visited, traversal)



# TASK 3: HASH TABLE (Separate Chaining)


class HashTable:
    def __init__(self, size):
        self.size = size
        self.table = [[] for _ in range(size)]

    def hash_function(self, key):
        return key % self.size

    # Insert
    def insert(self, key, value):
        index = self.hash_function(key)

        for pair in self.table[index]:
            if pair[0] == key:
                pair[1] = value
                return

        self.table[index].append([key, value])

    # Get
    def get(self, key):
        index = self.hash_function(key)

        for pair in self.table[index]:
            if pair[0] == key:
                return pair[1]

        return None

    # Delete
    def delete(self, key):
        index = self.hash_function(key)

        for i, pair in enumerate(self.table[index]):
            if pair[0] == key:
                del self.table[index][i]
                return True

        return False

    def display(self):
        print("\nHash Table:")
        for i, bucket in enumerate(self.table):
            print(f"Index {i}: {bucket}")



# MAIN PROGRAM


def main():
    
    print("DATA MANAGEMENT MINI TOOLKIT (DMMT)")
    

    
    # TASK 1: BST
    
    print("\n TASK 1: BINARY SEARCH TREE ")

    bst = BST()

    values = [50, 30, 70, 20, 40, 60, 80]
    for val in values:
        bst.insert(val)

    print("Initial Inorder Traversal:", bst.inorder_traversal())

    print("Search 20:", bst.search(20))
    print("Search 90:", bst.search(90))

    # Delete leaf node
    bst.delete(20)
    print("\nAfter deleting leaf node (20):")
    print("Inorder:", bst.inorder_traversal())

    # Create one child case
    bst.insert(65)
    bst.delete(60)
    print("\nAfter deleting node with one child (60):")
    print("Inorder:", bst.inorder_traversal())

    # Delete node with two children
    bst.delete(30)
    print("\nAfter deleting node with two children (30):")
    print("Inorder:", bst.inorder_traversal())

    
    # TASK 2: Graph
    
    print("\n TASK 2: GRAPH BFS + DFS ")

    g = Graph()

    edges = [
        ('A', 'B', 2),
        ('A', 'C', 4),
        ('B', 'D', 7),
        ('B', 'E', 3),
        ('C', 'E', 1),
        ('D', 'F', 5),
        ('E', 'D', 2),
        ('E', 'F', 6),
        ('C', 'F', 8)
    ]

    for u, v, w in edges:
        g.add_edge(u, v, w)

    g.print_graph()

    print("\nBFS Traversal from A:", g.bfs('A'))
    print("DFS Traversal from A:", g.dfs('A'))

    
    # TASK 3: Hash Table
    
    print("\n TASK 3: HASH TABLE ")

    ht = HashTable(5)

    keys = [
        (10, "Ten"),
        (15, "Fifteen"),
        (20, "Twenty"),
        (7, "Seven"),
        (12, "Twelve")
    ]

    for key, value in keys:
        ht.insert(key, value)

    ht.display()

    print("\nRetrieve key 10:", ht.get(10))
    print("Retrieve key 15:", ht.get(15))
    print("Retrieve key 12:", ht.get(12))

    ht.delete(15)
    print("\nAfter deleting key 15:")
    ht.display()


if __name__ == "__main__":
    main()