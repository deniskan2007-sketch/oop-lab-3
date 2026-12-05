import csv
import xml.etree.ElementTree as ET
from abc import ABC, abstractmethod
from sys import intern

from address import Address


class AddressReader(ABC):
    @abstractmethod
    def read(self, path):
        pass

    def make_address(self, fields):
        return Address(
            intern(fields["city"]),
            intern(fields["street"]),
            int(fields["house"]),
            int(fields["floor"]),
        )


class CsvReader(AddressReader):
    def read(self, path):
        with path.open(encoding="utf-8-sig", newline="") as file:
            rows = csv.DictReader(file, delimiter=";", strict=True)
            columns = {"city", "street", "house", "floor"}
            if not columns.issubset(rows.fieldnames or []):
                raise ValueError("В CSV нет нужных столбцов.")

            for row in rows:
                if None in row or None in row.values():
                    raise ValueError(f"В строке {rows.line_num} неверное число полей.")
                yield self.make_address(row)


class XmlReader(AddressReader):
    def read(self, path):
        with path.open("rb") as file:
            events = ET.iterparse(file, events=("start", "end"))
            _, root = next(events)
            if root.tag != "root":
                raise ValueError("В XML ожидался корневой элемент root.")

            for event, item in events:
                if event == "end" and item.tag == "item":
                    address = self.make_address(item.attrib)
                    root.clear()
                    yield address
