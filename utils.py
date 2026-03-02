import csv
import json


def save_to_json(data, filename="books.json"):
    if not data:
        print("Nenhum dado para salvar.")
        return

    with open(filename, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)

    print(f"Dados salvos em {filename}")


def save_to_csv(data, filename="books.csv"):
    if not data:
        print("Nenhum dado para salvar.")
        return

    keys = data[0].keys()

    with open(filename, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=keys)
        writer.writeheader()
        writer.writerows(data)

    print(f"\nDados salvos em {filename}")