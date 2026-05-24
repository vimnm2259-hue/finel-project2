# Хедр: Импорты и основные настройки скрипта
import nmap
import socket
import webbrowser
import os


def main():
    # Секция 1: Проверка прав доступа и инициализация сканера
    # Проверка на root (для быстрых SYN-сканов в Ubuntu это важно)
    if os.geteuid() != 0:
        print(
            "⚠️  Запусти скрипт через 'sudo python3 имя_файла.py' для максимальной скорости!"
        )

    nm = nmap.PortScanner()

    # Секция 2: Авто-определение локальной сети и сканирование портов
    # 1. Авто-определение сети
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.connect(("8.8.8.8", 80))
    ip = s.getsockname()[0]
    s.close()
    network = ".".join(ip.split(".")[:-1]) + ".0/24"

    print(f"📡 Твоя сеть: {network}")
    # Диапазон портов 5500-5510 для Go Live + стандартные веб-порты
    port_range = "5500-5510,80,8080,8443"

    print(f"🔎 Сканирую порты {port_range} через Nmap...")

    # Флаги: -sS (быстрый SYN скан), -T4 (агрессивный тайминг), --open (только живые)
    nm.scan(hosts=network, ports=port_range, arguments="-sS -T4 --open -n")

    links = []
    for host in nm.all_hosts():
        for proto in nm[host].all_protocols():
            for port in nm[host][proto].keys():
                # Авто-определение протокола
                pref = "https" if port in [443, 8443] else "http"
                url = f"{pref}://{host}:{port}"
                links.append(url)

    if links:
        print(f"\n🚀 НАЙДЕНО {len(links)} ТОЧЕК ВХОДА:")
        for i, url in enumerate(links, 1):
            print(f"{i}. {url}")

        choice = input("\nВведите номер (или Enter для выхода): ")
        if choice.isdigit() and 0 < int(choice) <= len(links):
            # В Ubuntu webbrowser.open откроет твой дефолтный браузер (Firefox/Chrome)
            webbrowser.open(links[int(choice) - 1])
    else:
        print("❌ Ничего не найдено. Убедись, что Go Live запущен.")


# Секция 3: Точка входа для запуска скрипта
if __name__ == "__main__":
    main()
