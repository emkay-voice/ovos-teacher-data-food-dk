"""Build food.json from the Danish Food Composition Database (Frida), version
6.1, May 2026 – DTU Fødevareinstituttet, published under CC BY 4.0.

    # download FCDB_6.1_Dataset.xlsx from https://doi.org/10.11583/DTU.32312844
    pip install openpyxl
    python tools/build.py FCDB_6.1_Dataset.xlsx

Each food the teachers know is one chosen food in the database (its FoodID is
kept), so every number can be traced back to
https://frida.fooddata.dk/food/<FoodID>. "sugar" is the database's "Sum
sugars" (total sugars) – the same as the other packages.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from common import convert, write  # noqa: E402

OUT = Path(__file__).resolve().parents[1] / "ovos_teacher_data_food_dk" / "data" / "food.json"

#: the teachers' food -> FoodID. The Cooking Teacher's list, then what the
#: Tooth Teacher's "How much sugar?" adds (drinks and sweet things children have)
FOODS = {
    "carrot": 24, "broccoli": 17, "cucumber": 388, "lettuce": 627, "onion": 716, "tomato": 52,
    "pepper": 38, "apple": 2, "banana": 3, "orange": 70, "strawberry": 1, "pear": 9,
    "bread": 701, "rye_bread": 1670, "rice": 1252, "pasta": 305, "oats": 480, "potato": 4,
    "chicken": 795, "fish": 72, "egg": 1665, "beans": 1810, "lentils": 1807, "milk": 33,
    "cheese": 148, "yoghurt": 12, "butter": 1052, "oil": 1483, "sweets": 1118, "cake": 281,
    "fizzy_drink": 1889, "salmon": 30, "beef": 818, "peas": 55, "spinach": 50, "kiwi": 1858,
    "blueberries": 1848, "avocado": 616, "chocolate": 675, "milk_chocolate": 675, "crisps": 132, "orange_juice": 1863,
    "honey": 1176, "liver_paste": 1010, "peanut_butter": 1162,
    # the Tooth Teacher's
    "apple_juice": 194, "squash": 1893, "chocolate_milk": 1107, "energy_drink": 2384,
    "fruit_yoghurt": 1286, "ice_cream": 535, "ketchup": 1262, "raisins": 880, "cornflakes": 395,
    "diet_fizzy_drink": 1890,
}

#: the database's ParameterID -> (the teachers' nutrient, its unit in the database)
PARAMS = {
    356: ("energy_kcal", "kcal"), 137: ("energy_kj", "kJ"), 218: ("protein", "g"), 141: ("fat", "g"),
    172: ("carbohydrate", "g"), 168: ("fibre", "g"), 245: ("sugar", "g"), 47: ("vitamin_c", "mg"),
    12: ("vitamin_a", "µg"), 126: ("vitamin_d", "µg"), 38: ("vitamin_b12", "µg"), 143: ("folate", "µg"),
    108: ("calcium", "mg"), 162: ("iron", "mg"), 165: ("potassium", "mg"), 201: ("sodium", "mg"),
    184: ("magnesium", "mg"), 274: ("zinc", "mg"),
}


def main(xlsx):
    import openpyxl
    wb = openpyxl.load_workbook(xlsx, read_only=True)
    names = {row[2]: row[0] for row in list(wb["Food"].iter_rows(values_only=True))[1:]}
    wanted = set(FOODS.values())
    values = {}
    for row in wb["Data_Normalised"].iter_rows(min_row=2, values_only=True):
        food, param, value = row[0], row[3], row[7]
        if food in wanted and param in PARAMS and value not in (None, "NULL", ""):
            values.setdefault(food, {})[PARAMS[param][0]] = convert(value, PARAMS[param][1], PARAMS[param][0])
    foods = {}
    for food, fid in FOODS.items():
        if fid not in names:
            raise SystemExit(f"FoodID {fid} ({food}) is not in {xlsx}")
        foods[food] = {"code": str(fid), "name": names[fid], "per_100g": values.get(fid, {})}
    write(OUT, META, foods)


META = json.loads(Path(__file__).with_name("meta.json").read_text(encoding="utf-8"))

if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    main(sys.argv[1])
