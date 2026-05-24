# Dashboard Module
import matplotlib.pyplot as plt


def show_chart(data):

    labels = []
    values = []

    for i, item in enumerate(data):
        labels.append(f"Traffic {i+1}")
        values.append(item["allocated"])

    plt.figure(figsize=(8, 5))

    plt.bar(labels, values)

    plt.xlabel("Traffic")
    plt.ylabel("Allocated Bandwidth")
    plt.title("QoS Bandwidth Allocation")

    plt.show()