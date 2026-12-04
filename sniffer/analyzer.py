
from scapy.all import IP, IPv6, TCP, UDP, ICMP, DNS, Raw


def analyze_packet(packet):

    packet_info = {
        "source_ip": "Unknown",
        "destination_ip": "Unknown",
        "protocol": "Unknown",
        "source_port": "N/A",
        "destination_port": "N/A",
        "packet_size": len(packet),
        "payload": "No payload"
    }

    # Extract IP addresses
    if packet.haslayer(IP):
        packet_info["source_ip"] = packet[IP].src
        packet_info["destination_ip"] = packet[IP].dst

    elif packet.haslayer(IPv6):
        packet_info["source_ip"] = packet[IPv6].src
        packet_info["destination_ip"] = packet[IPv6].dst

    # Identify DNS first
    if packet.haslayer(DNS):
        packet_info["protocol"] = "DNS"

    elif packet.haslayer(TCP):
        packet_info["protocol"] = "TCP"

    elif packet.haslayer(UDP):
        packet_info["protocol"] = "UDP"

    elif packet.haslayer(ICMP):
        packet_info["protocol"] = "ICMP"

    # Extract TCP ports
    if packet.haslayer(TCP):
        packet_info["source_port"] = packet[TCP].sport
        packet_info["destination_port"] = packet[TCP].dport

    # Extract UDP ports
    elif packet.haslayer(UDP):
        packet_info["source_port"] = packet[UDP].sport
        packet_info["destination_port"] = packet[UDP].dport

    # Extract limited payload preview
    if packet.haslayer(Raw):

        raw_data = bytes(packet[Raw].load)

        packet_info["payload"] = raw_data[:30].hex()

        if len(raw_data) > 30:
            packet_info["payload"] += "..."

    return packet_info
