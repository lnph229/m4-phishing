
import csv
import ipaddress
from pathlib import Path
from urllib.parse import urlsplit

file_path = Path(__file__).resolve().parents[2] / "data/processed/url_features.csv"

with open(file_path, "r", encoding="utf-8-sig", newline="") as f:
    reader = csv.DictReader(f)
    rows = list(reader)

errors = []

for row in rows:
    ma = row["ma"]
    url = row["url"]
    parsed = urlsplit(url)

    hostname = parsed.hostname or ""
    path = parsed.path

    # Kiem tra dia chi IP
    try:
        ipaddress.ip_address(hostname)
        expected_ip = True
    except ValueError:
        expected_ip = False

    if row["is_ip"].lower() != str(expected_ip).lower():
        errors.append((ma, "is_ip"))

    # Kiem tra Punycode
    expected_punycode = "xn--" in hostname.lower()

    if row["is_punycode"].lower() != str(expected_punycode).lower():
        errors.append((ma, "is_punycode"))

    # Kiem tra HTTPS
    expected_https = parsed.scheme.lower() == "https"

    if row["is_https"].lower() != str(expected_https).lower():
        errors.append((ma, "is_https"))

    # Kiem tra do dai
    checks = {
    "url_length": len(url),
    "hostname_length": len(hostname),
    "path_length": len(path),
    "dot_count": hostname.count("."),
    "hyphen_count": hostname.count("-")
}

    for column, expected in checks.items():
        if int(row[column]) != expected:
            errors.append((ma, column))

print("TONG SO URL:", len(rows))
print("SO LOI PHAT HIEN:", len(errors))

if errors:
    print("\nCHI TIET LOI:")
    for ma, column in errors:
        print(ma, "-", column)
else:
    print("PASS: Tat ca dac trung duoc kiem tra deu khop")
