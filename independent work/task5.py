from pathlib import Path


def analyze_logs(path: Path) -> dict[str, int]:
    # Во множестве храним все уникальные IP, в словаре — счётчики запросов со статусом 200.
    addresses = set()
    successful = {}
    with path.open(encoding="utf-8") as logs:
        for line in logs:
            if not line.strip():
                continue
            # Разбираем строку вида [IP] [STATUS] и снимаем квадратные скобки.
            ip, status = line.split()
            ip = ip.strip("[]")
            addresses.add(ip)
            if status.strip("[]") == "200":
                successful[ip] = successful.get(ip, 0) + 1
    # Для адресов без успешных запросов выводим 0.
    return {ip: successful.get(ip, 0) for ip in sorted(addresses)}


if __name__ == "__main__":
    print("IP-адреса и количество запросов со статусом 200:")
    for ip, count in analyze_logs(Path(__file__).with_name("logs.txt")).items():
        print(f"{ip}: {count}")
