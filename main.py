import ipaddress
import re
from urllib.parse import urlparse


def is_valid_ip(entry):
    try:
        ipaddress.ip_address(entry)
        return True
    except ValueError:
        return False


def is_valid_url(entry):
    try:
        result = urlparse(entry)
        return result.scheme in ("http", "https") and result.netloc
    except Exception:
        return False


def is_valid_fqdn(entry):
    fqdn_regex = re.compile(
        r"^(?=.{1,253}$)(?!-)[A-Za-z0-9-]{1,63}(?<!-)(\.[A-Za-z]{2,})+$"
    )
    return bool(fqdn_regex.match(entry))


def detect_entry_type(entry):
    entry = entry.strip().lower()
    if is_valid_ip(entry):
        return "ip"
    elif is_valid_url(entry):
        return "url"
    elif is_valid_fqdn(entry):
        return "fqdn"
    return "unknown"


def infer_file_type(entries, sample_size=10):
    samples = entries[:sample_size]
    scores = {"ip": 0, "url": 0, "fqdn": 0}
    for e in samples:
        etype = detect_entry_type(e)
        if etype in scores:
            scores[etype] += 1
    best_type = max(scores, key=scores.get)
    if scores[best_type] >= int(0.8 * len(samples)):
        return best_type
    return "unknown"


# === Main Execution ===
def main():
    file_path = r"C:\Users\verma\Desktop\forti_sdk\fortinet_sdk\Mixture_edl.txt"
    with open(file_path, "r") as f:
        entries = [line.strip() for line in f if line.strip()]

    inferred_type = infer_file_type(entries)
    print(f"Inferred EDL type: {inferred_type}")


if __name__ == "__main__":
    main()
