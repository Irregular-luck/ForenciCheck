
import json
from pathlib import Path
from datetime import datetime, timezone

from hasher import calculate_hash


def create_manifest(evidence_folder, output_file):

    evidence_folder = Path(evidence_folder).resolve()
    output_file = Path(output_file)

    if not evidence_folder.is_dir():
        raise ValueError("Evidence folder does not exist.")

    files = []

    for file_path in sorted(evidence_folder.rglob("*")):

        if file_path.is_symlink() or not file_path.is_file():
            continue

        file_hash = calculate_hash(file_path)

        if file_hash is None:
            raise OSError(f"Could not hash {file_path}")

        stats = file_path.stat()

        file_info = {
            "filename": str(file_path.relative_to(evidence_folder)),
            "size_bytes": stats.st_size,
            "modified_time": datetime.fromtimestamp(
                stats.st_mtime, timezone.utc
            ).isoformat(),
            "sha256": file_hash
        }

        files.append(file_info)

    manifest = {
        "project": "ForensiCheck",
        "algorithm": "SHA-256",
        "created_at": datetime.now(timezone.utc).isoformat(),
        "evidence_count": len(files),
        "files": files
    }

    output_file.parent.mkdir(parents=True, exist_ok=True)

    with output_file.open("w", encoding="utf-8") as file:
        json.dump(manifest, file, indent=4)

    print(f"Manifest created: {output_file}")
    print(f"Files recorded: {len(files)}")


def load_manifest(manifest_file):

    with open(manifest_file, "r", encoding="utf-8") as file:
        manifest = json.load(file)

    if manifest.get("project") != "ForensiCheck":
        raise ValueError("Invalid manifest.")

    if manifest.get("algorithm") != "SHA-256":
        raise ValueError("Unsupported hashing algorithm.")

    if not isinstance(manifest.get("files"), list):
        raise ValueError("Invalid manifest file list.")

    return manifest
