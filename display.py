
def display_packet(packet_info, packet_number):

    print("\n" + "=" * 75)

    print(f"PACKET NUMBER: {packet_number}")

    print("=" * 75)

    print(f"Source IP Address      : {packet_info['source_ip']}")

    print(f"Destination IP Address : {packet_info['destination_ip']}")

    print(f"Protocol               : {packet_info['protocol']}")

    print(f"Source Port            : {packet_info['source_port']}")

    print(f"Destination Port       : {packet_info['destination_port']}")

    print(f"Packet Size            : {packet_info['packet_size']} bytes")

    print(f"Payload Preview        : {packet_info['payload']}")

    print("=" * 75)


def display_summary(total_packets):

    print("\n\n===================================")

    print("       CAPTURE SUMMARY")

    print("===================================")

    print(f"Total Packets Captured: {total_packets}")

    print("===================================")
