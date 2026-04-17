# SDN Traffic Classification and Filtering using POX

##  Problem Statement

The objective of this project is to implement an SDN-based solution using Mininet and POX controller to demonstrate controller-switch interaction, flow rule design (match-action), and network behavior.

##  Tools Used

* Mininet
* POX Controller
* OpenFlow
* iperf
* ping

##  Project Description

This project implements a traffic classification system in Software Defined Networking (SDN). The controller captures packets using Packet_in events and classifies them into TCP, UDP, and ICMP.

Based on match-action logic:

* TCP traffic is allowed
* ICMP traffic is allowed
* UDP traffic is blocked

##  Network Topology

* 1 Switch (s1)
* 3 Hosts (h1, h2, h3)

## Setup and Execution Steps

### Step 1: Start Controller

cd pox
./pox.py log.level --DEBUG traffic

### Step 2: Start Mininet

sudo mn --topo single,3 --controller=remote

### Step 3: Run Tests

#### ICMP Test

h1 ping -c 5 h2

#### TCP Test

h2 iperf -s &
h1 iperf -c 10.0.0.2

#### UDP Test (Blocked)

h2 iperf -s -u &
h1 iperf -c 10.0.0.2 -u

##  Expected Output

* ICMP packets are successfully transmitted
* TCP traffic is successfully transmitted
* UDP traffic is blocked
* Controller logs display packet classification and statistics


##  Performance Observation

* Latency measured using ping
* Throughput measured using iperf
* Packet statistics observed from controller logs

##  Conclusion

The project successfully demonstrates SDN concepts including controller-switch interaction, packet classification, and flow rule enforcement using match-action logic.

##  References

* https://mininet.org/
* https://github.com/noxrepo/pox
