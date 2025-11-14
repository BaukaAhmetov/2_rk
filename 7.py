sorted_degrees = sorted(out_deg)

plt.plot(sorted_degrees, marker="o")
plt.title("Sorted Out-Degree Plot")
plt.xlabel("Node Index (sorted)")
plt.ylabel("Out-degree")
plt.show()