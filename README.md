# Cloud Data Center Traffic Flow Optimization

## 1. Real-World Problem Context

Modern cloud computing systems depend on efficient data transmission between gateways, data centers, load balancers, databases, and end users. Network congestion may reduce system performance and create delays for customers. This project focuses on optimizing traffic flow in a cloud computing and data center network using a Maximum Flow Model.

---

## 2. Problem Definition

The objective of this project is to determine the maximum possible amount of data traffic that can be transmitted from the main cloud gateway to the customer zone without exceeding network capacity limitations.

The project applies the Maximum Flow Problem from network optimization models in Quantitative Decision Making.

---

## 3. Network Model

This project uses a directed network graph.

- Source Node: S
- Sink Node: T

The edges represent network connections between infrastructure components.

The capacities represent the maximum bandwidth that can pass through each connection.

---

## 4. Nodes and Edges

### Nodes

| Node | Description |
|---|---|
| S | Main Cloud Gateway |
| DC1 | Primary Data Center |
| DC2 | Secondary Data Center |
| LB1 | Load Balancer 1 |
| LB2 | Load Balancer 2 |
| DB | Database Cluster |
| CDN | Content Delivery Network |
| T | Customer Zone |

### Edges and Capacities

| From | To | Capacity |
|---|---|---|
| S | DC1 | 40 |
| S | DC2 | 35 |
| S | CDN | 20 |
| DC1 | LB1 | 25 |
| DC1 | DB | 15 |
| DC2 | LB1 | 10 |
| DC2 | LB2 | 25 |
| CDN | T | 20 |
| LB1 | T | 30 |
| LB2 | T | 25 |
| DB | T | 15 |
| DB | LB2 | 10 |

---

## 5. Selected Algorithm

This project uses the Maximum Flow Algorithm provided by the NetworkX Python library.

The algorithm calculates the maximum possible traffic flow from the source node to the sink node while respecting all edge capacity constraints.

---

## 6. Python Implementation

The project was implemented using Python.

Main libraries:

- pandas
- networkx
- matplotlib

The Python code:

1. Reads network data from a CSV file
2. Creates a directed graph
3. Applies the maximum flow algorithm
4. Visualizes the network
5. Saves the results

---

## 7. Results

The optimization model successfully calculated the maximum traffic flow of the network. The calculated maximum flow value is 75.

The generated network visualization can be found in:

```text
results/network_visualization.png
```

The numerical output can be found in:

```text
results/solution_output.txt
```

---

## 8. Managerial Interpretation

The results show the maximum amount of traffic that can be transferred through the cloud network infrastructure without exceeding link capacities.

This analysis helps managers:

- identify bottlenecks
- improve network efficiency
- optimize infrastructure investment decisions
- reduce congestion risks
- improve service quality

The model can support decision-making in cloud infrastructure planning and network traffic management.

---

## 9. How to Run the Code

Install required libraries:

```bash
pip install -r requirements.txt
```

Run the Python script:

```bash
python src/solution.py
```

---

## 10. References

- Winston, W. L. (Operations Research / Quantitative Decision Making concepts)
- NetworkX Python Documentation
- Cloud Computing Network Infrastructure concepts