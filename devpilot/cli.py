"""Command-line interface for DevPilot."""

import argparse

from devpilot.health import inspect_repository


def main():
    parser = argparse.ArgumentParser(
        prog="devpilot",
        description="Developer productivity and repository health toolkit.",
    )
    parser.add_argument("command", choices=["check"])
    parser.add_argument("directory", nargs="?", default=".")

    args = parser.parse_args()
    report = inspect_repository(args.directory)

    print("\nDevPilot Repository Health Report")
    print("=" * 36)

    if "error" in report:
        print(f"ERROR: {report['error']}")
        raise SystemExit(1)

    for key, value in report.items():
        print(f"{key.replace('_', ' ').title()}: {value}")

    print("=" * 36)


if __name__ == "__main__":
    main()
