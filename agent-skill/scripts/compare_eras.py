#!/usr/bin/env python3
"""Small deterministic helper for comparing supported Internet Time Machine eras.

This script formats a comparison request; it does not invent historical facts.
Evidence-backed content belongs in the skill's reference documents.
"""
from argparse import ArgumentParser

SUPPORTED_ERAS = (1990, 2000, 2010, 2020, 2030, 2050)
TOPICS = (
    "Technology",
    "Internet",
    "Communication",
    "Mobile Phones",
    "Entertainment",
    "Fashion",
    "Lifestyle",
    "Education",
    "Daily Life",
    "Digital Culture",
    "Online Services",
)


def main() -> None:
    parser = ArgumentParser(description="Prepare an Internet Time Machine era comparison.")
    parser.add_argument("start_year", type=int, choices=SUPPORTED_ERAS)
    parser.add_argument("end_year", type=int, choices=SUPPORTED_ERAS)
    parser.add_argument("--topic", choices=TOPICS, default="Internet")
    parser.add_argument("--region", default="Global", help="Geographic scope for the research.")
    args = parser.parse_args()

    if args.start_year == args.end_year:
        parser.error("Choose two different years for a comparison.")

    print("# Internet Time Machine comparison request")
    print(f"- Earlier era: {args.start_year}")
    print(f"- Later era: {args.end_year}")
    print(f"- Topic: {args.topic}")
    print(f"- Geography: {args.region}")
    if args.start_year >= 2030 or args.end_year >= 2030:
        print("- Evidence label: Future years are scenarios, not historical facts.")
    print("- Research requirement: verify claims and attach sources.")
    print("- Do not infer missing statistics or present speculation as fact.")


if __name__ == "__main__":
    main()
