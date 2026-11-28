class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        parents = [i for i in range(n)]
        size = [1] * n
        num_groups = n

        def find(node):
            while node != parents[node]:
                parents[node] = parents[parents[node]]
                node = parents[node]
            return node
        
        def union(node1, node2):
            parent1, parent2 = find(node1), find(node2)

            if parent1 == parent2:
                return False
            
            if size[parent1] >= size[parent2]:
                parents[parent2] = parent1
                size[parent1] += size[parent2]
            else:
                parents[parent1] = parent2
                size[parent2] += size[parent1]
            return True

        for node1, node2 in edges:
            if union(node1, node2):
                num_groups -= 1

        return num_groups            
