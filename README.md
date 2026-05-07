# CVE Analysis and Attack-Defense Tree Generator

A Python tool that analyzes CVE (Common Vulnerabilities and Exposures) data and generates structured attack-defense trees in formats compatible with security modeling tools like CAIRIS and ATSyra.

## Features

- Parse and analyze CVE data
- Generate structured threat models
- Output in multiple formats:
  - JSON for general use
  - DOT format for Graphviz visualization
  - XML format for CAIRIS import
- Support for including:
  - Attacker profiles
  - Attack steps
  - System mitigations
  - CVSS scores
  - CWE references

## Installation

1. Create and activate a virtual environment:
```bash
python -m venv .venv
.venv\Scripts\activate  # On Windows
source .venv/bin/activate  # On Unix/MacOS
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

Run the example script:

```bash
python example.py
```

This will:
1. Process a sample CVE (CVE-2021-34527 - PrintNightmare)
2. Generate an attack-defense tree
3. Output the tree in multiple formats:
   - attack_tree.dot (Graphviz)
   - attack_tree.xml (CAIRIS)
   - JSON (printed to console)

## Output Formats

### Graphviz DOT
Use Graphviz to visualize the attack tree:
```bash
dot -Tpng attack_tree.dot -o attack_tree.png
```

### CAIRIS XML
The generated XML file can be imported into CAIRIS for further analysis.

### JSON
The JSON output provides a machine-readable format of the attack-defense tree.
