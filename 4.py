from networkx.algorithms import community

comm_gen = community.girvan_newman(Gu)
first_split = next(comm_gen)

communities = [list(c) for c in first_split]

print("Detected communities:", len(communities))
print("Sizes:", [len(c) for c in communities])