class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        """
        Valid Tree Requirements:
        - Tree has all components connected
        - No cycles
        """
        parent = [i for i in range(n)]
        size = [1] * n
        num_groups = n

        def find(node):
            while node != parent[node]:
                parent[node] = parent[parent[node]]
                node = parent[node]
            return node
    
        def union(node1, node2):
            parent1, parent2 = find(node1), find(node2)

            if parent1 == parent2:
                #Cycle Detected
                return False
            
            if size[parent1] > size[parent2]:
                parent[parent2] = parent1
                size[parent1] += size[parent2]
            else:
                parent[parent1] = parent2
                size[parent2] += size[parent1]
            #Return True, if no cycle
            return True  

        for node1, node2 in edges:
            if not union(node1, node2):
                return False
            num_groups -= 1

        #If everything is connected, then we have 1 component hence 1 groupd
        return True if num_groups == 1 else False 
                
            

