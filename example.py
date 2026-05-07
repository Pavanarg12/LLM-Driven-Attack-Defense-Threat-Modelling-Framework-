from cve_analyzer.core import analyze_cve, generate_graphviz_dot, generate_cairis_xml
import json

# Sample CVE data
cve_data = {
    "attacker": "Remote Attacker / APT33",
    "cve_id": "CVE-2021-34527",
    "cwe": "CWE-269: Improper Privilege Management",
    "cvss": "8.8",
    "goal": "Gain SYSTEM-level access via Print Spooler vulnerability",
    "attack_steps": [
        "Send malicious print request",
        "Trigger vulnerability in Windows Print Spooler",
        "Achieve arbitrary code execution with SYSTEM privileges"
    ],
    "mitigations": [
        "Apply Microsoft patch (July 2021)",
        "Disable Print Spooler service",
        "Restrict driver installation permissions via Group Policy",
        "Audit and isolate vulnerable hosts"
    ]
}

def main():
    # Analyze CVE and create structured model
    analysis = analyze_cve(cve_data)
    
    # Generate DOT representation
    dot_output = generate_graphviz_dot(analysis)
    with open("attack_tree.dot", "w") as f:
        f.write(dot_output)
    print("Generated Graphviz DOT file: attack_tree.dot")
    
    # Generate CAIRIS XML
    xml_output = generate_cairis_xml(analysis)
    with open("attack_tree.xml", "w") as f:
        f.write(xml_output)
    print("Generated CAIRIS XML file: attack_tree.xml")
    
    # Print JSON representation
    print("\nJSON representation:")
    print(json.dumps(analysis.model_dump(), indent=2))

if __name__ == "__main__":
    main()
