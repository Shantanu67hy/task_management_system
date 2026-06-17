class Graph:
    def __init__(self):
        self.nodes = {}
        
        def add_edge(self , node , neighbor):
            if node not in self.nodes:
                self.nodes[node] = []
            self.nodes[node].append(neighbor)

    