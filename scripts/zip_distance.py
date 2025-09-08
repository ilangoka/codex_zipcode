#!/usr/bin/env python3
"""
ZIP/postal code distance calculator.

Examples:
  python scripts/zip_distance.py 94109 10001 -u mi
  python scripts/zip_distance.py SW1A1AA EC1A1BB -c GB -u km
"""

import argparse
import math
import sys

try:
    import pgeocode  # offline postal-code database
except ImportError:
    sys.stderr.write("Missing dependency 'pgeocode'. Install with: pip install pgeocode\n")
    sys.exit(1)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Compute great-circle distance between two postal codes."
    )
    parser.add_argument("zip1", help="First ZIP/postal code (e.g., 94109)")
    parser.add_argument("zip2", help="Second ZIP/postal code (e.g., 10001)")
    parser.add_argument(
        "-c",
        "--country",
        default="US",
        help="ISO 2-letter country code (default: US). Examples: US, CA, GB.",
    )
    parser.add_argument(
        "-u",
        "--unit",
        choices=["mi", "km"],
        default="mi",
        help="Output unit (default: mi).",
    )
    return parser.parse_args()


def distance_km(zip1: str, zip2: str, country: str = "US") -> float:
    dist = pgeocode.GeoDistance(country.upper()).query_postal_code(zip1, zip2)
    try:
        value = float(dist)
    except Exception:
        value = float("nan")
    if math.isnan(value):
        raise ValueError(
            f"Could not resolve postal codes for '{zip1}' and '{zip2}' in {country}."
        )
    return value


def main() -> None:
    args = parse_args()
    km = distance_km(args.zip1, args.zip2, args.country)
    value = km if args.unit == "km" else km * 0.621371
    print(f"{value:.2f} {args.unit}")


if __name__ == "__main__":
    try:
        main()
    except ValueError as exc:
        sys.stderr.write(str(exc) + "\n")
        sys.exit(2)

