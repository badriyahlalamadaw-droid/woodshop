# === Stage 20: Текстовая гистограмма ===
# Project: WoodShop
def print_volume_histogram(volumes, bar_char="█"):
    if not volumes:
        return
    min_vol = min(volumes)
    max_vol = max(volumes)
    if max_vol == min_vol:
        range_span = 1
    else:
        range_span = max_vol - min_vol
    buckets = 10
    bucket_width = range_span / buckets if range_span else 1
    counts = [0] * buckets
    for volume in volumes:
        index = int((volume - min_vol) / bucket_width)
        if index >= buckets:
            index = buckets - 1
        counts[index] += 1
    max_count = max(counts) if counts else 1
    for i in range(buckets):
        label = "%.0f-%.0f" % (min_vol + i * bucket_width, min_vol + (i + 1) * bucket_width)
        bar = bar_char * (counts[i] / max_count if max_count else 0)
        print("%-12s |%s" % (label, bar))


def summarize_volume_distribution(volumes, bar_char="█"):
    if not volumes:
        return "Нет данных по объёму."
    min_vol = min(volumes)
    max_vol = max(volumes)
    total = sum(volumes)
    average = total / len(volumes)
    print("Распределение объёма (единиц):")
    print("Минимум: %.2f, Максимум: %.2f, Среднее: %.2f" % (min_vol, max_vol, average))
    print("Частота по 10 интервалам:")
    print(print_volume_histogram(volumes, bar_char))
    return "Распределение объёма от %s до %s (среднее %s)." % (min_vol, max_vol, average)
