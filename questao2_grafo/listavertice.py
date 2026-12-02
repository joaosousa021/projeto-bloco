class HashVertice:
    def __init__(self):
        self.vertices_map = {}

    def adicionar(self, u, v):
        if u == v:
            return False
        self.vertices_map.setdefault(u, set())
        self.vertices_map.setdefault(v, set())
        if v in self.vertices_map[u]:
            return False
        self.vertices_map[u].add(v)
        self.vertices_map[v].add(u)
        return True

    def vertices(self):
        return list(self.vertices_map.keys())
