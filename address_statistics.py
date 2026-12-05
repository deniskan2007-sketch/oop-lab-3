from collections import Counter


class AddressStatistics:
    def __init__(self):
        self.address_counts = Counter()
        self.buildings_by_city = {}

    def add(self, address):
        self.address_counts[address] += 1

        if address.city not in self.buildings_by_city:
            self.buildings_by_city[address.city] = [0, 0, 0, 0, 0]

        if 1 <= address.floor <= 5:
            self.buildings_by_city[address.city][address.floor - 1] += 1

    def duplicates(self):
        for address, count in self.address_counts.items():
            if count > 1:
                yield address, count
