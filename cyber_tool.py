
import os
import sys
import json
import socket
import platform
import urllib.request
import datetime

GREEN = "\033[92m"
BLUE = "\033[94m"
RED = "\033[91m"
YELLOW = "\033[93m"
RESET = "\033[0m"

HISTORY_FILE = "cyber_history.json"
REPORT_FILE = "cyber_report.txt"


def load_history():
    if os.path.exists(HISTORY_FILE):
        try:
            with open(HISTORY_FILE, "r", encoding="utf-8") as file:
                return json.load(file)
        except (OSError, json.JSONDecodeError):
            return []
    return []


history = load_history()


def register(message):
    now = datetime.datetime.now().strftime("%d/%m/%Y %H:%M:%S")

    history.append({
        "date": now,
        "message": message
    })

    with open(HISTORY_FILE, "w", encoding="utf-8") as file:
        json.dump(history, file, indent=4, ensure_ascii=False)


def header():
    print(GREEN + """
========================================
             CYBER TOOL 6.0
              OFFICIAL EDITION
========================================
""" + RESET)


def dns_lookup():
    domain = input("Digite o dominio: ").strip()

    if not domain:
        print(RED + "Dominio vazio." + RESET)
        return

    try:
        ip = socket.gethostbyname(domain)
        print(GREEN + f"IP encontrado: {ip}" + RESET)
        register(f"DNS {domain}: {ip}")

    except socket.gaierror:
        print(RED + "Dominio nao encontrado." + RESET)
        register(f"Falha DNS: {domain}")


def internet_test():
    try:
        with urllib.request.urlopen(
            "https://www.google.com", timeout=5
        ) as response:
            print(GREEN + f"Internet ONLINE: HTTP {response.status}" + RESET)
            register("Teste de internet: ONLINE")

    except Exception:
        print(RED + "Internet OFFLINE ou indisponivel." + RESET)
        register("Teste de internet: OFFLINE")


def local_ip():
    try:
        ip = socket.gethostbyname(socket.gethostname())
        print(GREEN + f"IP local: {ip}" + RESET)
        register(f"IP local: {ip}")

    except OSError:
        print(RED + "Nao foi possivel consultar o IP." + RESET)


def system_info():
    print(BLUE + "\n--- INFORMACOES DO SISTEMA ---" + RESET)
    print("Sistema:", platform.system())
    print("Versao:", platform.version())
    print("Python:", platform.python_version())
    print("Arquitetura:", platform.architecture()[0])
    print("Computador:", platform.node())

    register("Diagnostico do sistema realizado")


def show_history():
    print(BLUE + "\n--- HISTORICO ---" + RESET)

    if not history:
        print("Nenhum registro encontrado.")
        return

    for item in history:
        print(f"[{item['date']}] {item['message']}")


def save_report():
    with open(REPORT_FILE, "w", encoding="utf-8") as file:
        file.write("CYBER TOOL 6.0 - RELATORIO\n")
        file.write("=" * 40 + "\n\n")

        for item in history:
            file.write(
                f"[{item['date']}] {item['message']}\n"
            )

    print(GREEN + f"Relatorio salvo: {os.path.abspath(REPORT_FILE)}" + RESET)


def menu():
    while True:
        os.system("cls" if os.name == "nt" else "clear")
        header()

        print("[1] Consultar dominio")
        print("[2] Testar internet")
        print("[3] Mostrar IP local")
        print("[4] Diagnostico do sistema")
        print("[5] Historico permanente")
        print("[6] Salvar relatorio")
        print("[7] Sair")

        choice = input(GREEN + "\nCYBER >> " + RESET).strip()

        if choice == "1":
            dns_lookup()
        elif choice == "2":
            internet_test()
        elif choice == "3":
            local_ip()
        elif choice == "4":
            system_info()
        elif choice == "5":
            show_history()
        elif choice == "6":
            save_report()
        elif choice == "7":
            print(GREEN + "CYBER TOOL encerrado. Ate a proxima!" + RESET)
            break
        else:
            print(RED + "Opcao invalida!" + RESET)

        input("\nPressione ENTER para continuar...")


if __name__ == "__main__":
    menu()
