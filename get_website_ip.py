import socket


def get_all_ips(domain: str) -> list[str]:
    domain = domain.strip()
    if "//" in domain:
        domain = domain.split("//", 1)[1]
    domain = domain.split("/", 1)[0].strip()

    results = socket.getaddrinfo(domain, None)
    ips = []
    for item in results:
        ip = item[4][0]
        if ip not in ips:
            ips.append(ip)
    return ips


if __name__ == "__main__":
    website = input("Enter Web Site Domain: ")
    try:
        for ip in get_all_ips(website):
            print(ip)
    except socket.gaierror:
        print("Fail to resolve domain.")
