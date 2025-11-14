plt.figure(figsize=(10,5))

plt.subplot(1,2,1)
pos1 = nx.spring_layout(G, seed=24)
nx.draw(G, pos1, node_size=70, with_labels=False)
plt.title("Spring Layout")

plt.subplot(1,2,2)
pos2 = nx.circular_layout(G)
nx.draw(G, pos2, node_size=70, with_labels=False)
plt.title("Circular Layout")

plt.show()