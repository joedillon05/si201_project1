from project1 import load_csv_to_dicts

# ---- USUAL TESTS ----
def test_load_usual_1():
    data = load_csv_to_dicts("data/penguins.csv")
    assert len(data) > 0, "Data should not be empty."

def test_load_usual_2():
    data = load_csv_to_dicts("data/penguins.csv")
    first = data[0]
    assert "species" in first, "species column should exist."

# ---- EDGE TESTS ----
def test_load_edge_1():
    # File does not exist
    try:
        load_csv_to_dicts("data/does_not_exist.csv")
        assert False, "Should raise FileNotFoundError"
    except FileNotFoundError:
        assert True

def test_load_edge_2():
    # Check numeric conversion works
    data = load_csv_to_dicts("data/penguins.csv")
    first = data[0]
    val = first.get("body_mass_g")
    assert isinstance(val, (int, float, type(None))), "body_mass_g must be numeric"