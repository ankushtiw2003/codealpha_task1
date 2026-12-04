
from sniffer.capture import capture_packets
from sniffer.analyzer import analyze_packet
from sniffer.display import display_packet, display_summary
from sniffer.csv_writer import save_packet


# Global packet counter
packet_count = 0


# Function to process every captured packet
def process_packet(packet):

    global packet_count

    # Increase packet counter
    packet_count += 1

    # Analyze packet
    packet_info = analyze_packet(packet)

    # Display packet information
    display_packet(packet_info, packet_count)

    # Save packet information in CSV
    save_packet(packet_info)


# Main function
def main():

    print("\n======================================")
    print("       BASIC NETWORK SNIFFER")
    print("======================================")

    print("\n1. Capture 10 packets")
    print("2. Capture 50 packets")
    print("3. Capture packets continuously")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        total_to_capture = 10

    elif choice == "2":
        total_to_capture = 50

    elif choice == "3":
        total_to_capture = 0

    else:
        print("\nInvalid choice!")
        return

    print("\nStarting Network Sniffer...")

    # Start capturing packets
    capture_packets(
        packet_handler=process_packet,
        packet_count=total_to_capture
    )

    # Display final summary
    display_summary(packet_count)

    print("\nPacket information saved in output/packets.csv")


# Run the program
if __name__ == "__main__":
    main()
