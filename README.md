# Hierarchical Campus Network Design & Performance Evaluation

Course project (Topic 15) designing and benchmarking a segmented three-tier campus network against a flat baseline and a RIPv2 variant in Cisco Packet Tracer.

**Team:** Kandarp Sanket Pandya, Ansh Tomar, Rahil Tanna

## Topology Overview
- **Scale:** VLSM plan carved from `10.20.0.0/22` sized for 250+ hosts (310 usable IPs across 6 VLANs) with 21 representative active endpoints + 1 external WAN server (`SRV-EXT` at `203.0.113.2`).
- **Layer 2:** VLANs 10 (Admin), 20 (Engineering), 30 (Guest Wi-Fi), 40 (VoIP), 50 (Data Center), 99 (Management/Native), Rapid-PVST+, LACP EtherChannel (`Po1` on `Dist-SW1` <-> `Dist-SW2`), PortFast + BPDU Guard.
- **Layer 3 & Redundancy:** Inter-VLAN SVIs with DHCP relay (`SRV-DHCP` at `10.20.1.40`), HSRP v2 (`1s` hello / `3s` hold), OSPF Area 0 (`auto-cost reference-bandwidth 1000`), and an asymmetric WAN edge (1-hop `1.544 Mbps` Serial backup vs. 3-hop `1 Gbps` Ethernet primary).
- **Security:** Inbound Extended ACLs (`ACL_GUEST_IN` on VLAN 30, `ACL_ENG_IN` on VLAN 20) mirrored across both distribution switches.

## Repository Structure
- `topologies/` — Cisco Packet Tracer files (`00_l2_ready.pkt`, `01_baseline_flat.pkt`, `02_ripv2_comparison.pkt`, `03_proposed_enterprise_ospf.pkt`)
- `configs/` — Plain-text Cisco IOS / IOS-XE configurations for distribution and core/WAN routers plus the RIPv2 protocol swap
- `data/` — Raw CSV measurement logs from Experiments 1–4
- `analysis/` — Python script (`generate_plots.py`) using `pandas` and `matplotlib`
- `figures/` — Generated PNG charts used in the report

## Reproduction Steps
1. Open `topologies/03_proposed_enterprise_ospf.pkt` in Cisco Packet Tracer 8.2+ and click **Fast Forward Time (`>>`)** twice so Rapid-PVST+, LACP, HSRP, and OSPF converge.
2. Verify status on `Dist-SW1`, `Dist-SW2`, and `Core-R1` using `show etherchannel summary`, `show standby brief`, and `show ip ospf neighbor`.
3. From `Eng-PC1`, run `tracert 203.0.113.2` to confirm OSPF routes over the 1 Gbps transit path (`Core-R2` -> `Transit-R3` -> `Edge-WAN`).
4. From `Guest-Lap1`, run `ping 10.20.1.42` (allowed), `ping 203.0.113.2` (allowed), and `ping 10.20.1.43` (blocked by `ACL_GUEST_IN`).
5. Open `topologies/02_ripv2_comparison.pkt`, fast-forward twice, and run `tracert 203.0.113.2` from `Eng-PC1` to observe RIPv2 selecting the 1.544 Mbps Serial link (`10.20.2.22`).
6. Install Python dependencies (`pip install pandas matplotlib`) and run `python3 analysis/generate_plots.py` to regenerate all figures from `data/*.csv`.
