import csv
import xml.etree.ElementTree as ET
from pathlib import Path
from time import perf_counter

from address_statistics import AddressStatistics
from readers import CsvReader, XmlReader


def print_statistics(statistics, seconds):
    print("\nДублирующиеся записи:")
    found = False
    for address, count in statistics.duplicates():
        found = True
        print(
            f"{address.city}, {address.street}, дом {address.house}, "
            f"этажей {address.floor} — {count} раз(а)"
        )
    if not found:
        print("Дубликатов нет.")

    print("\nЗдания по городам:")
    print("Город | 1 этаж | 2 этажа | 3 этажа | 4 этажа | 5 этажей")
    for city, counts in sorted(statistics.buildings_by_city.items()):
        print(city, *counts, sep=" | ")

    print(f"\nВремя чтения и подсчёта: {seconds:.3f} с\n")


def main():
    readers = {".csv": CsvReader(), ".xml": XmlReader()}

    while True:
        try:
            command = input("Путь к CSV или XML (выход: exit): ").strip()
            if command.lower() == "exit":
                break

            path = Path(command.strip('"'))
            reader = readers.get(path.suffix.lower())
            if reader is None:
                print("Введите путь к файлу с расширением .csv или .xml.")
                continue

            start = perf_counter()
            statistics = AddressStatistics()
            for address in reader.read(path):
                statistics.add(address)
            print_statistics(statistics, perf_counter() - start)
        except EOFError:
            break
        except KeyboardInterrupt:
            print("\nДля выхода введите exit.")
        except (OSError, ValueError, KeyError, TypeError, csv.Error, ET.ParseError) as error:
            print(f"Не удалось обработать файл: {error}")


if __name__ == "__main__":
    main()
