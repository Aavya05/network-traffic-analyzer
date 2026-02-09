import logging

def setup_logger():
    logging.basicConfig(
        filename="network.log",
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )
