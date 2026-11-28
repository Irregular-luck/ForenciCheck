
from pathlib import Path

from hasher import calculate_hash
from manifest import load_manifest


def verify_evidence(evidence_folder, manifest_file):

    evidence_folder = Path(evidence_folder).resolve()
    manifest = load_manifest(manifest_file)

    if not evidence_folder.is_dir():
        raise ValueError("Evidence folder does not exist.")

    original_files = {
        item["filename"]: item
        for item in manifest["files"]
    }

    current_files = {}

    for file_path in evidence_folder.rglob("*"):

        if file_path.is_symlink() or not file_path.is_file():
            continue

        relative_path = str(
            file_path.relative_to(evidence_folder)
        )

        current_files[relative_path] = file_path

    results = []

    for filename, original in original_files.items():

        if filename not in current_files:
            status = "MISSING"

        else:
            current_hash = calculate_hash(current_files[filename])

            if current_hash is None:
                status = "ERROR"
            elif current_hash == original["sha256"]:
                status = "UNCHANGED"
            else:
                status = "MODIFIED"

        results.append({
            "filename": filename,
            "status": status
        })

    for filename in current_files:

        if filename not in original_files:

            results.append({
                "filename": filename,
                "status": "NEW"
            })

    return results
