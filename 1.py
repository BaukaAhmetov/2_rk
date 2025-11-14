import networkx as nx

# Generate a DIFFERENT graph for second student
G0 = nx.scale_free_graph(60, seed=99)   # bigger + different seed
G = nx.DiGraph((u, v) for u, v in G0.edges() if u != v)

# Undirected version for community detection
Gu = G.to_undirected()

print("Nodes:", G.number_of_nodes())
print("Edges:", G.number_of_edges())