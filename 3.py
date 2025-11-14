import matplotlib.pyplot as plt
from sympy.abc import G

out_deg = [d for _, d in G.out_degree()]

plt.hist(out_deg, bins=range(0, max(out_deg)+2), align="left")
plt.xlabel("Out-degree")
plt.ylabel("Frequency")
plt.title("Node Degree Distribution")
plt.show()