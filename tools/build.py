"""Build food.json from Frida (DTU Fødevareinstituttet) – NOT RUN YET.

We wait for DTU's answer on whether the data may be redistributed (see
LICENSE-NOTES.md). The build reads Frida's own download (an .xlsx with one
row per food and nutrient), so when the answer is yes:

    # download "Frida data" from https://frida.fooddata.dk/data as frida.xlsx
    pip install openpyxl
    python tools/build.py frida.xlsx

FOODS is filled in once the food numbers are chosen from that download.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from common import write  # noqa: E402,F401

OUT = Path(__file__).resolve().parents[1] / "ovos_teacher_data_food_dk" / "data" / "food.json"

#: the teacher's food -> Frida FoodID (to be chosen)
FOODS = {}


def main(xlsx=None):
    raise SystemExit("Waiting for DTU's licence answer – see LICENSE-NOTES.md. No data is built yet.")


if __name__ == "__main__":
    main(*sys.argv[1:])
