from urllib.parse import urlsplit
import ipaddress
import re
import tldextract

def chuan_hoa_url(url):
    url = url.strip()

    if not url:
        return ""

    if "://" not in url:
        url = "http://" + url

    return url

def kiem_tra_ip(hostname):
    try:
        ipaddress.ip_address(hostname)
        return True
    except ValueError:
        return False
    
def kiem_tra_punycode(hostname):
    return "xn--" in hostname.lower()


def phan_tich_ten_mien(hostname):
    ket_qua = tldextract.TLDExtract(
        suffix_list_urls=()
    )(hostname)

    return {
        "subdomain": ket_qua.subdomain,
        "domain": ket_qua.domain,
        "suffix": ket_qua.suffix,
        "registered_domain": ket_qua.top_domain_under_public_suffix
    }
    
#print(phan_tich_ten_mien("login.example.com.vn"))
def trich_xuat_dac_trung(url):
    url = chuan_hoa_url(url)

    parsed = urlsplit(url)

    hostname = parsed.hostname or ""

    thong_tin_mien = phan_tich_ten_mien(hostname) if hostname else {
        "subdomain": "",
        "domain": "",
        "suffix": "",
        "registered_domain": ""
    }

    return {
        "url": url,
        "scheme": parsed.scheme,
        "hostname": hostname,
        "is_ip": kiem_tra_ip(hostname) if hostname else False,
        "is_punycode": kiem_tra_punycode(hostname),
        "is_https": parsed.scheme.lower() == "https",
        "url_length": len(url),
        "hostname_length": len(hostname),
        "path": parsed.path,
        "path_length": len(parsed.path),
        "dot_count": hostname.count("."),
        "hyphen_count": hostname.count("-"),
        "digit_ratio": sum(c.isdigit() for c in hostname) / len(hostname)
            if hostname else 0,
        **thong_tin_mien
    }
    
if __name__ == "__main__":
    url = input("Nhap URL: ")

    ket_qua = trich_xuat_dac_trung(url)

    for ten, gia_tri in ket_qua.items():
        print(f"{ten}: {gia_tri}")