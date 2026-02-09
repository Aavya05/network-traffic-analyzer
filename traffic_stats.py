class TrafficStats:
    def __init__(self):
        self.protocol_count = {
            "TCP": 0,
            "UDP": 0,
            "ICMP": 0,
            "OTHER": 0
        }

    def update(self, protocol):
        if protocol in self.protocol_count:
            self.protocol_count[protocol] += 1
        else:
            self.protocol_count["OTHER"] += 1

    def display(self):
        print("\n--- Traffic Statistics ---")
        for proto, count in self.protocol_count.items():
            print(f"{proto}: {count}")
