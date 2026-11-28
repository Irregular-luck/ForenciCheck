
import argparse
from pathlib import Path
import json
from datetime import datetime, timezone

from manifest import create_manifest
from verifier import verify_evidence


def generate_report(results):

    Path("reports").mkdir(exist_ok=True)

    report = {
        "project": "ForensiCheck",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "results": results
    }

    filename = (
        "reports/report_"
        + datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
        + ".json"
    )

    with open(filename, "w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)

    print(f"\nReport saved: {filename}")


def main():

    parser = argparse.ArgumentParser(
        description="ForensiCheck - Digital Evidence Integrity Tool"
    )

    subparsers = parser.add_subparsers(
        dest="command",
        required=True
    )

    create_parser = subparsers.add_parser("create")
    create_parser.add_argument("folder")
    create_parser.add_argument("manifest")

    verify_parser = subparsers.add_parser("verify")
    verify_parser.add_argument("folder")
    verify_parser.add_argument("manifest")

    args = parser.parse_args()

    try:

        if args.command == "create":

            create_manifest(args.folder, args.manifest)

        elif args.command == "verify":

            results = verify_evidence(
                args.folder,
                args.manifest
            )

            print("\n--- EVIDENCE VERIFICATION ---\n")

            for result in results:
                print(
                    f"{result['status']:<12} "
                    f"{result['filename']}"
                )

            generate_report(results)

    except (OSError, ValueError, KeyError, json.JSONDecodeError) as error:
        print(f"Application error: {error}")


if __name__ == "__main__":
    main()
