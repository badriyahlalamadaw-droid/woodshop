# === Stage 15: История изменений ===
# Project: WoodShop
import datetime


class ChangeLog:
    def __init__(self):
        self.entries = []

    def add(self, product_name, field, old_value, new_value):
        entry = {
            'timestamp': datetime.datetime.now().isoformat(),
            'product': product_name,
            'field': field,
            'old_value': old_value,
            'new_value': new_value,
        }
        self.entries.append(entry)
        return entry

    def get(self, product_name):
        return [entry for entry in self.entries if entry['product'] == product_name]

    def clear(self):
        self.entries = []


class Product:
    def __init__(self, name, species, volume, status):
        self.name = name
        self.species = species
        self.volume = volume
        self.status = status
        self.change_log = ChangeLog()

    def update_name(self, new_name):
        old = self.name
        self.name = new_name
        self.change_log.add(self.name, 'name', old, new_name)

    def update_species(self, new_species):
        old = self.species
        self.species = new_species
        self.change_log.add(self.name, 'species', old, new_species)

    def update_volume(self, new_volume):
        old = self.volume
        self.volume = new_volume
        self.change_log.add(self.name, 'volume', old, new_volume)

    def update_status(self, new_status):
        old = self.status
        self.status = new_status
        self.change_log.add(self.name, 'status', old, new_status)

    def get_history(self):
        return self.change_log.get(self.name)

    def __repr__(self):
        return f"Product(name={self.name}, species={self.species}, volume={self.volume}, status={self.status})"


if __name__ == '__main__':
    chair = Product('Стул', 'дуб', 2500, 'в работе')
    print('До изменений:', chair)
    chair.update_status('готов')
    chair.update_volume(2600)
    print('История:', chair.get_history())
    print('После изменений:', chair)
