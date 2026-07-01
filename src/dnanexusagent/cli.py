"""Command-line entry point for DNAnexusAgent."""

import logging
import os

from dnanexusagent.server import main as server_main

logger = logging.getLogger("DNAnexusAgent")


def main() -> None:
    log_level = os.getenv("DNANEXUS_LOG_LEVEL", "INFO")
    logging.basicConfig(level=getattr(logging, log_level.upper(), logging.INFO))
    logger.info("Starting DNAnexusAgent")
    server_main(log_level=log_level)


if __name__ == "__main__":
    main()
