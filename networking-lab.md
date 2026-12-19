# Cisco networking practice notes

Reproducible practice scenario based on topics studied at Dorset College. This document is a lab plan; no Packet Tracer file or packet captures are included.

## Topology
Two access switches (S1 and S2), each connected to a multilayer switch MLS1. Two workstations per access switch, in separate VLANs.

| VLAN | Purpose | Subnet | Gateway |
|---|---|---|---|
| 10 | Support | 192.168.10.0/24 | 192.168.10.254 |
| 20 | Operations | 192.168.20.0/24 | 192.168.20.254 |
| 99 | Native | none | none |

## Access switch example
Assume Fa0/1 and Fa0/2 are workstation ports and Gi0/1 is the uplink; adapt interface names to the device.

```
vlan 10
 name SUPPORT
vlan 20
 name OPERATIONS
vlan 99
 name NATIVE
interface fa0/1
 switchport mode access
 switchport access vlan 10
interface fa0/2
 switchport mode access
 switchport access vlan 20
interface gi0/1
 switchport mode trunk
 switchport trunk native vlan 99
 switchport trunk allowed vlan 10,20,99
 switchport nonegotiate
```

## Multilayer switch
Create the same VLANs and configure each uplink as a matching trunk (set dot1q encapsulation before trunk mode only on models requiring it). Then configure SVIs:

```
ip routing
interface vlan 10
 ip address 192.168.10.254 255.255.255.0
 no shutdown
interface vlan 20
 ip address 192.168.20.254 255.255.255.0
 no shutdown
ip dhcp excluded-address 192.168.10.254
ip dhcp excluded-address 192.168.20.254
ip dhcp pool SUPPORT
 network 192.168.10.0 255.255.255.0
 default-router 192.168.10.254
ip dhcp pool OPERATIONS
 network 192.168.20.0 255.255.255.0
 default-router 192.168.20.254
```

## Optional EtherChannel extension

In a separate practice topology, configure two equal-speed interfaces on each side as access VLAN 1 and create an LACP channel group in active mode. Ensure consistent settings at both ends. Verify bundled member ports with `show etherchannel summary`.

## Verification checklist
- `show vlan brief`: correct access-port membership.
- `show interfaces trunk`: VLANs allowed and matching native VLANs.
- `show ip interface brief`: VLAN interfaces up/up.
- `show ip route`: connected subnets visible.
- `show ip dhcp binding`: leases assigned after PCs request DHCP.
- Ping same-VLAN and inter-VLAN hosts; investigate gateways, trunk VLAN lists, subnet masks and SVI state when connectivity fails.

Record actual command outputs and screenshots after recreating the lab.
