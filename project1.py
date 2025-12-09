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
                # Attempt numeric conversion
                if v is None or v == "":
                    clean_row[k] = None
                else:
                    try:
                        if "." in v:
                            clean_row[k] = float(v)
                        else:
                            clean_row[k] = int(v)
                    except ValueError:
                        clean_row[k] = v  # keep as string
            data.append(clean_row)
    return data