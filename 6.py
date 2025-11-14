bet = nx.betweenness_centrality(G)

top5 = sorted(bet.items(), key=lambda x: x[1], reverse=True)[:5]
top_nodes = {n for n, _ in top5}

pos = nx.spring_layout(G, seed=20)
node_colors = ["crimson" if n in top_nodes else "skyblue" for n in G.nodes()]
node_sizes = [330 if n in top_nodes else 110 for n in G.nodes()]

plt.figure(figsize=(7,7))
nx.draw(G, pos, node_color=node_colors, node_size=node_sizes, with_labels=False)
plt.title("Top-5 Most Influential Nodes")
plt.show()