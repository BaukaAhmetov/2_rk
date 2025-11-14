pos = nx.spring_layout(G, seed=11)

plt.figure(figsize=(7,7))
nx.draw(G, pos, node_size=70, with_labels=False)
plt.title("Force-Directed Web Graph Layout")
plt.show()