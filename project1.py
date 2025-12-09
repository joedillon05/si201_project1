import csv

def load_csv_to_dicts(filepath):
    """
    Loads a CSV file into a list of dictionaries.
    Converts numeric values to int or float when possible.
    Returns: list of dictionaries, one per row.
    """
    data = []
    with open(filepath, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            clean_row = {}
            for k, v in row.items():
                if v is None or v == "":
                    clean_row[k] = None
                else:
                    try:
                        if "." in v:
                            clean_row[k] = float(v)
                        else:
                            clean_row[k] = int(v)
                    except ValueError:
                        clean_row[k] = v
            data.append(clean_row)
    return data


def calc_avg_body_mass_by_species_island(data):
    """
    For each (species, island) combination, compute the average body_mass_g.
    Uses columns: 'species', 'island', 'body_mass_g'.
    Returns: dict where key = (species, island), value = average body mass.
    """
    sums = {}
    counts = {}

    for row in data:
        species = row.get("species")
        island = row.get("island")
        mass = row.get("body_mass_g")

        if species is None or island is None or mass is None:
            continue

        key = (species, island)
        sums[key] = sums.get(key, 0) + mass
        counts[key] = counts.get(key, 0) + 1

    averages = {}
    for key in sums:
        averages[key] = sums[key] / counts[key]

    return averages
def calc_heavy_penguin_percent_by_species(data):
    """
    For each species, compute the percentage of penguins that are 'heavy'.
    'Heavy' is defined as body_mass_g >= 4500 and flipper_length_mm >= 200.
    Uses columns: 'species', 'body_mass_g', 'flipper_length_mm'.
    Returns: dict mapping species -> percentage (0 to 100).
    """
    total_counts = {}
    heavy_counts = {}

    for row in data:
        species = row.get("species")
        mass = row.get("body_mass_g")
        flipper = row.get("flipper_length_mm")

        if species is None or mass is None or flipper is None:
            continue

        total_counts[species] = total_counts.get(species, 0) + 1

        if mass >= 4500 and flipper >= 200:
            heavy_counts[species] = heavy_counts.get(species, 0) + 1

    percentages = {}
    for species in total_counts:
        heavy = heavy_counts.get(species, 0)
        total = total_counts[species]
        percentages[species] = (heavy / total) * 100

    return percentages

def write_results(outfile, avg_mass_dict, heavy_pct_dict):
    """
    Write the results of both calculations to a text file.
    """
    with open(outfile, "w", encoding="utf-8") as f:
        f.write("Penguins Data Analysis Results\n")
        f.write("================================\n\n")

        # Section 1: Average body mass by (species, island)
        f.write("1) Average body mass (g) by (species, island):\n")
        for (species, island), avg_mass in sorted(avg_mass_dict.items()):
            line = f"  - Species: {species}, Island: {island} -> {avg_mass:.2f} g\n"
            f.write(line)

        f.write("\n")

        # Section 2: Heavy penguin percentage by species
        f.write("2) Percentage of 'heavy' penguins by species\n")
        f.write("   (Heavy = body_mass_g >= 4500 and flipper_length_mm >= 200)\n")
        for species, pct in sorted(heavy_pct_dict.items()):
            line = f"  - Species: {species} -> {pct:.1f}% heavy\n"
            f.write(line)

def run_all():
    """
    Load data, run both calculations, and write results to output/results.txt.
    """
    data = load_csv_to_dicts("data/penguins.csv")

    avg_mass = calc_avg_body_mass_by_species_island(data)
    heavy_pct = calc_heavy_penguin_percent_by_species(data)

    write_results("output/results.txt", avg_mass, heavy_pct)


if __name__ == "__main__":
    run_all()