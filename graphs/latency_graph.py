

import matplotlib.pyplot as plt

# Scenario 1: h1 → h2 (2 hosts)
rtt1 = [0.459, 0.089, 0.100, 0.101, 0.101, 0.096, 0.096, 0.112, 0.104, 0.099]

# Scenario 2: h1 → h3 (3 hosts topology)
rtt2 = [1.88, 0.103, 0.086, 0.097, 0.118, 0.119, 0.116, 0.112, 0.109, 0.235]

# Packet numbers
x1 = range(1, len(rtt1) + 1)
x2 = range(1, len(rtt2) + 1)

# Plot graphs
plt.plot(x1, rtt1, marker='o', label="Path 1: h1 → h2 (2 hosts)")
plt.plot(x2, rtt2, marker='s', label="Path 2: h1 → h3 (3 hosts)")

# Labels and title
plt.title("Network Delay Measurement using Mininet")
plt.xlabel("Packet Number")
plt.ylabel("RTT (ms)")
plt.legend()
plt.grid()

# Save and show
plt.savefig("latency.png")
plt.show()

