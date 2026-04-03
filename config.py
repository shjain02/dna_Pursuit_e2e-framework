
from __future__ import annotations

import os
import time
from pathlib import Path

from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parent / ".env")


def unique_name(prefix: str = "Client") -> str:
    return f"{prefix}_{int(time.time() * 1000)}"


EXPECTED_PURSUIT_COUNTRY = "Algeria"
EXPECTED_PURSUIT_SECTOR = "Telecom, Media and Entertainment"
EXPECTED_PURSUIT_PROPOSAL_TYPE = "RFI"

BASE_URL = os.environ["BASE_URL"]
DNA_USERNAME = os.environ["DNA_USERNAME"]
DNA_PASSWORD =  os.environ["DNA_PASSWORD"]
