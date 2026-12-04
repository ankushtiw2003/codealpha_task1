# 🛡️ Basic Network Sniffer

A Python-based network packet capturing and analysis tool developed using **Scapy**.

## 📌 Project Overview

The Basic Network Sniffer is a Python application that captures network packets and analyzes their information. It helps users understand how data travels through a network and how different network protocols work.

## 🎯 Objectives

- Capture live network traffic packets.
- Identify source and destination IP addresses.
- Identify network protocols such as TCP, UDP, ICMP, and DNS.
- Extract source and destination port numbers.
- Display packet sizes.
- View a limited hexadecimal preview of packet payloads.
- Save captured packet information in a CSV file.

## 🛠️ Technologies Used

- Python 3
- Scapy
- CSV
- VS Code
- macOS Terminal

## 📂 Project Structure

```text
basic-network-sniffer/
│
├── main.py
├── requirements.txt
├── README.md
├── .gitignore
│
└── sniffer/
    ├── __init__.py
    ├── analyzer.py
    ├── capture.py
    ├── csv_writer.py
    └── display.py
```

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/ankushtiw2003/codealpha_tasks.git
```

### 2. Open the project folder

```bash
cd codealpha_tasks
```

### 3. Create a virtual environment

```bash
python3 -m venv venv
```

### 4. Activate the virtual environment

```bash
source venv/bin/activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

## ▶️ How to Run

Run the following command on macOS:

```bash
sudo ./venv/bin/python main.py
```

Administrative permissions may be required for packet capturing.

## 📊 Features

1. Live Packet Capturing
2. IP Address Extraction
3. Protocol Identification
4. Port Number Extraction
5. Packet Size Analysis
6. Payload Preview
7. CSV Report Generation

## 📁 Output

Captured packet information is displayed in the terminal and saved in a CSV file.

The CSV report can contain:

- Source IP
- Destination IP
- Protocol
- Source Port
- Destination Port
- Packet Size
- Payload Preview

## 🔐 Security Notice

This project is developed for educational and authorized network monitoring purposes only.

Capture traffic only on networks and devices you own or have explicit permission to monitor. Avoid collecting or sharing sensitive packet data.

## 🚀 Future Improvements

- Graphical User Interface (GUI)
- Real-time network traffic visualization
- Protocol-based packet filtering
- Network traffic statistics
- Advanced packet analysis

## 👨‍💻 Author

**Ankush Tiwari**

GitHub: [ankushtiw2003](https://github.com/ankushtiw2003)

## 📜 License

This project is available for educational purposes.
