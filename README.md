# SDN Network Delay Measurement using Mininet and POX

## 📌 Objective

To measure and analyze network latency between hosts using Mininet and an SDN controller (POX).

---

## ⚙️ Tools Used

* Mininet (network emulator)
* POX Controller (SDN controller)
* Wireshark (packet capture)
* Python (Matplotlib for graph plotting)

---

## 🧪 Experiment Setup

### 🔹 Controller Setup

The POX controller is started using:

```
cd pox
./pox.py forwarding.l2_learning
```

### 🔹 Mininet Setup

The network is created using:

```
sudo mn --controller=remote
```

---

## 🔁 Scenarios Performed

### ✅ Scenario 1: Normal Communication

* Host h1 successfully communicates with h2
* Ping results show 0% packet loss
* Initial packet delay is high due to controller involvement

### ❌ Scenario 2: Blocked Communication

* Link between switch (s1) and host (h2) is disabled
* Ping fails with "Destination Host Unreachable"
* Demonstrates network failure condition

---

## 📊 Performance Analysis

* RTT (Round Trip Time) measured using ping
* First packet shows higher delay due to controller processing
* Subsequent packets have lower delay due to installed flow rules

---

## 📡 Wireshark Analysis

* ICMP packets captured during ping operation
* Echo request and reply observed
* Confirms packet transmission between hosts

---

## 📈 Graph Analysis

* RTT values plotted using Python (Matplotlib)
* Graph shows delay variation between packets
* Demonstrates SDN behavior clearly

---

## ▶️ How to Run the Project

### 1. Start POX Controller

```
cd pox
./pox.py forwarding.l2_learning
```

### 2. Start Mininet

```
sudo mn --controller=remote
```

### 3. Run Ping Test

```
h1 ping h2
```

### 4. Block Link (for second scenario)

```
link s1 h2 down
h1 ping h2
```

---

## 📂 Project Structure

```
sdn-project/
├── graphs/
│   └── latency_graph.py
├── screenshots/
│   ├── normal_ping.png
│   ├── blocked_ping.png
│   ├── wireshark_icmp.png
│   └── latency.png
└── README.md
```

---

## 📈 Conclusion

* SDN separates control and data planes
* Controller dynamically installs flow rules
* Initial packet delay is higher due to controller involvement
* Network behaves differently under link failure conditions

---

## 🧠 Key Learning

* Understanding of SDN architecture
* Flow rule installation process
* Network latency behavior
* Packet analysis using Wireshark
