from packet_sniffer import PacketSniffer
from traffic_stats import TrafficStats
from logger_config import setup_logger
from scapy.all import sniff

def main():
    setup_logger()
    stats = TrafficStats()
    sniffer = PacketSniffer(stats)

    try:
        print("Starting network traffic analysis... Press Ctrl+C to stop.")
        sniff(prn=sniffer.process_packet, store=False)
    except KeyboardInterrupt:
        print("\nStopping analysis...")
        stats.display()

if __name__ == "__main__":
    main()
