
import csv
import os


def save_packet(packet_info, filename="output/packets.csv"):

    # Create output folder if it does not exist
    os.makedirs(os.path.dirname(filename), exist_ok=True)

    # Define CSV column names
    fieldnames = [
        "source_ip",
        "destination_ip",
        "protocol",
        "source_port",
        "destination_port",
        "packet_size",
        "payload"
    ]

    # Check whether CSV file already contains data
    file_exists = os.path.exists(filename)
    file_empty = not file_exists or os.path.getsize(filename) == 0

    # Open CSV file in append mode
    with open(filename, "a", newline="") as file:

        writer = csv.DictWriter(file, fieldnames=fieldnames)

        # Write headings only for a new or empty file
        if file_empty:
            writer.writeheader()

        # Save packet information
        writer.writerow(packet_info)

