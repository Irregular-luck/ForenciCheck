# ForensiCheck
### Digital Evidence Integrity & Verification

<p align="center">
  A Python-based digital forensics utility for verifying the integrity of digital evidence using SHA-256 cryptographic hashing.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.13-blue?logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Domain-Digital%20Forensics-64748b" />
  <img src="https://img.shields.io/badge/Hash-SHA--256-0f766e" />
  <img src="https://img.shields.io/badge/Status-Development-orange" />
  <img src="https://img.shields.io/badge/License-MIT-green" />
</p>

---

## Overview

**ForensiCheck** is a lightweight digital forensics tool developed in Python to assess the integrity of digital evidence.

It generates SHA-256 cryptographic hashes, maintains evidence manifests, collects file metadata, and compares files against previously recorded integrity information.

By identifying modified, missing, and newly introduced files, ForensiCheck demonstrates how cryptographic hashing can support digital evidence verification.

## Key Features

| Feature | Description |
|---|---|
| SHA-256 Hashing | Generates cryptographic fingerprints of files. |
| Evidence Manifest | Stores file information in structured JSON format. |
| Metadata Collection | Records filenames, file sizes and modification timestamps. |
| Integrity Verification | Compares current hashes against recorded hashes. |
| Change Detection | Identifies modified, missing and newly added files. |
| Automated Reporting | Generates JSON reports of verification results. |
| Recursive Scanning | Processes files across nested directories. |

## Architecture

```text
                  FORENSICHECK
                        |
             +----------+----------+
             |                     |
        Evidence Input         Manifest Input
             |                     |
             v                     |
       SHA-256 Engine               |
             |                     |
             v                     v
       Current Hashes ------> Verification
                                   |
                    +--------------+--------------+
                    |              |              |
                UNCHANGED       MODIFIED        MISSING
                    |
                  NEW FILES
                    |
                    v
              JSON Report
```

## Technology Stack

- **Language:** Python 3.13
- **Cryptography:** SHA-256 (`hashlib`)
- **File Handling:** `pathlib`, `os`
- **Data Storage:** JSON
- **Command-Line Interface:** `argparse`
- **Timestamp Management:** `datetime`

No third-party dependencies are required.

## Project Structure

```text
ForensiCheck/
│
├── main.py                 # Application entry point
├── hasher.py               # SHA-256 hash generation
├── manifest.py             # Evidence manifest management
├── verifier.py             # Integrity verification
│
├── evidence/               # Evidence files for testing
├── manifests/              # Original evidence manifests
├── reports/                # Generated verification reports
│
└── README.md
```

## Installation & Setup

### Prerequisites

- Python 3.10 or later
- Git
- Visual Studio Code (recommended)

### Clone the Repository

```bash
git clone https://github.com/Irregular-luck/ForensiCheck.git
```

### Navigate to the Project

```bash
cd ForensiCheck
```

### Prepare the Evidence Directory

Place your sample files inside the `evidence/` directory.

## Usage

ForensiCheck currently supports two primary operations.

### 1. Generate an Evidence Manifest

Create an initial integrity record of the evidence files.

```bash
python main.py create evidence manifests/original.json
```

This operation calculates SHA-256 hashes and records relevant file metadata.

### 2. Verify Evidence Integrity

Compare the current evidence against the original manifest.

```bash
python main.py verify evidence manifests/original.json
```

The application calculates fresh hashes and compares them against the recorded values.

## Verification Results

ForensiCheck classifies files into the following categories:

| Status | Interpretation |
|---|---|
| `UNCHANGED` | Current hash matches the recorded hash. |
| `MODIFIED` | Current hash differs from the recorded hash. |
| `MISSING` | Previously recorded file cannot be found. |
| `NEW` | File was not included in the original manifest. |
| `ERROR` | File could not be read or hashed. |

## Example Output

```text
--- EVIDENCE VERIFICATION ---

UNCHANGED    document.txt
MODIFIED     image.jpg
MISSING      notes.txt
NEW          additional.txt

Report saved: reports/report_20261128_120000.json
```

*Illustrative output.*

## Security Concepts

This project explores practical applications of:

- Cryptographic Hash Functions
- SHA-256 Algorithm
- Digital Evidence Integrity
- File Metadata Analysis
- Digital Forensics Fundamentals
- Evidence Verification
- Chain of Custody Principles

## Development Roadmap

- [x] SHA-256 hash generation
- [x] Evidence manifest generation
- [x] Basic integrity verification
- [x] Detection of modified, missing and new files
- [x] JSON verification reports
- [ ] Digital signatures for manifests
- [ ] Chain of custody tracking
- [ ] SQLite-based evidence management
- [ ] Graphical user interface
- [ ] CSV and PDF report generation
- [ ] Advanced metadata collection

## Limitations

ForensiCheck is an educational prototype intended to demonstrate evidence integrity verification.

- The current manifest is not digitally signed.
- Manifest authenticity is not independently verified.
- Hash matching does not establish the origin or authenticity of evidence.
- The application does not perform forensic disk acquisition or write-blocking.
- It is not intended to replace professional digital forensic investigation tools.

## Future Scope

Future development will focus on improving evidence management, introducing cryptographically signed manifests, implementing chain-of-custody documentation, and developing a graphical investigation interface.

## Author

**Muhammed Nidal N**

Computer Science & Design | Cybersecurity Enthusiast

GitHub: [@Irregular-luck](https://github.com/Irregular-luck)

---

<p align="center">
  <sub>Developed as a hands-on project to explore digital forensics, cryptographic hashing, and evidence integrity.</sub>
</p>