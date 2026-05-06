import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt
import os

# Create results folder
os.makedirs("results", exist_ok=True)

# Read CSV file
data = pd.read_csv("data/network_data.csv")

# Create directed graph
G = nx.DiGraph()

# Add edges
for _, row in data.iterrows():
    G.add_edge(
        row["source"],
        row["target"],
        capacity=int(row["capacity"])
    )

# Define source and sink
source = "S"
sink = "T"

# Solve maximum flow
flow_value, flow_dict = nx.maximum_flow(G, source, sink)

# Print result
print("Maximum Flow Value:", flow_value)
print("\nFlow Distribution:")

for node, flows in flow_dict.items():
    print(node, flows)

# Create graph layout
pos = nx.spring_layout(G, seed=42)

# Draw graph
plt.figure(figsize=(10, 7))

nx.draw(
    G,
    pos,
    with_labels=True,
    node_size=2500,
    node_color="lightblue",
    font_size=10,
    font_weight="bold",
    arrows=True
)

# Add capacity labels
edge_labels = nx.get_edge_attributes(G, "capacity")

nx.draw_networkx_edge_labels(
    G,
    pos,
    edge_labels=edge_labels
)

plt.title("Cloud Data Center Maximum Flow Network")

# Save visualization
plt.savefig("results/network_visualization.png")

# Show graph
plt.show()

# Save output
with open("results/solution_output.txt", "w") as file:
    file.write(f"Maximum Flow Value: {flow_value}\n\n")
    file.write("Flow Distribution:\n")

    for node, flows in flow_dict.items():
        file.write(f"{node}: {flows}\n")