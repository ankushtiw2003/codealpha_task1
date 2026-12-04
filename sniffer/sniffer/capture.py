
from scapy.all import sniff


def capture_packets(packet_handler, packet_count=0, interface=None):

    print("\n===================================")
    print("       NETWORK PACKET SNIFFER")
    print("===================================")

    print("\nStarting packet capture...")
    print("Press CTRL + C to stop capturing.\n")

    try:

        sniff(
            prn=packet_handler,
            count=packet_count,
            iface=interface,
            store=False
        )

    except PermissionError:

        print("\nError: Permission denied.")
        print("Please run the program with sudo.")

    except OSError as error:

        print("\nNetwork capture error:", error)

    except KeyboardInterrupt:

        print("\n\nPacket capturing stopped by user.")

    finally:

        print("\nPacket capture session ended.")
