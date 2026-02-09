from scapy.all import sniff, IP, TCP, UDP, ICMP
import logging

class PacketSniffer:
    def __init__(self, stats):
        self.stats = stats

    def process_packet(self, packet):
        if IP in packet:
            src = packet[IP].src
            dst = packet[IP].dst

            if packet.haslayer(TCP):
                protocol = "TCP"
            elif packet.haslayer(UDP):
                protocol = "UDP"
            elif packet.haslayer(ICMP):
                protocol = "ICMP"
            else:
                protocol = "OTHER"

            self.stats.update(protocol)

            logging.info(f"{protocol} Packet: {src} -> {dst}")
            print(f"{protocol} Packet: {src} -> {dst}")
