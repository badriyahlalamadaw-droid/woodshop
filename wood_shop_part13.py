# === Stage 13: Поиск дубликатов ===
# Project: WoodShop
import difflib


def normalize_name(name):
    text = name.strip().lower()
    text = difflib.get_identifiers_from_string(text)
    return " ".join(text)


def normalize_species(species):
    return species.strip().lower().replace(" ", "_")


def normalize_volume(volume):
    text = str(volume).strip().lower().replace(",", ".")
    return text


def normalize_item(item):
    return {
        "name": normalize_name(getattr(item, "name", "")),
        "species": normalize_species(getattr(item, "species", "")),
        "volume": normalize_volume(getattr(item, "volume", "")),
    }


def canonical_key(item):
    normalized = normalize_item(item)
    return (normalized["name"], normalized["species"], normalized["volume"])


def find_duplicate_items(items):
    groups = {}
    for item in items:
        key = canonical_key(item)
        groups.setdefault(key, []).append(item)
    duplicates = [group for group in groups.values() if len(group) > 1]
    duplicates.sort(key=lambda group: (group[0].name, group[0].species))
    return duplicates


def get_duplicate_keys(items):
    seen = set()
    duplicates = set()
    for item in items:
        key = canonical_key(item)
        if key in seen:
            duplicates.add(key)
        seen.add(key)
    return duplicates
