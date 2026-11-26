
import csv
from pathlib import Path

file_path = Path(__file__).resolve().parents[2] / "data/processed/url_features.csv"

with open(file_path, "r", encoding="utf-8-sig", newline="") as f:
    reader = csv.DictReader(f)
    rows = list(reader)

print("=== KIEM TRA SUBDOMAIN ===")

subdomain_empty = sum(
    1 for row in rows if not row["subdomain"].strip()
)

subdomain_present = len(rows) - subdomain_empty

print("Subdomain trong:", subdomain_empty)
print("Subdomain co gia tri:", subdomain_present)

print("\n=== CAC URL THIEU SUFFIX HOAC REGISTERED_DOMAIN ===")

missing_domain_rows = []

for row in rows:
    if not row["suffix"].strip() or not row["registered_domain"].strip():
        missing_domain_rows.append(row)

print("So URL bi anh huong:", len(missing_domain_rows))

for row in missing_domain_rows:
    print("\nMa:", row["ma"])
    print("URL:", row["url"])
    print("Hostname:", row["hostname"])
    print("Domain:", row["domain"])
    print("Suffix:", row["suffix"])
    print("Registered domain:", row["registered_domain"])

print("\n=== THONG KE SUFFIX ===")

suffix_count = {}

for row in rows:
    suffix = row["suffix"].strip() or "(trong)"
    suffix_count[suffix] = suffix_count.get(suffix, 0) + 1

for suffix, count in sorted(suffix_count.items()):
    print(suffix, ":", count)
