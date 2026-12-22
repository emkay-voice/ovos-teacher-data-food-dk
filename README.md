# <img src='https://raw.githubusercontent.com/emkay-voice/ovos-teacher-data-food-dk/main/icon.png' card_color='#37474F' width='50' height='50' style='vertical-align:bottom'/> ovos-teacher-data-food-dk

What is in the food – energy, protein, fat, carbohydrate, fibre, sugar,
vitamins and minerals per 100 g – from **Frida**, the Danish Food Composition Database (version 6.1, May
2026), packed as a data package for Emkay's
[Cooking Teacher](https://github.com/emkay-voice/ovos-skill-cooking-teacher) and
[Tooth Teacher](https://github.com/emkay-voice/ovos-skill-tooth-teacher)
("How much sugar?").

The data is not ours. It keeps its own licence (CC BY 4.0), so it lives
here, apart from the Apache-2.0 teacher code. See
[LICENSE-NOTES.md](LICENSE-NOTES.md) for what we know about the licence.

## Credit

Næringsindhold fra Fødevaredatabanken (Frida), version 6.1, maj 2026, DTU Fødevareinstituttet (CC BY 4.0). Nutrient values from the Danish Food Composition Database, version 6.1, May 2026, National Food Institute, Technical University of Denmark (CC BY 4.0).

Source: The Danish Food Composition Database (Frida), version 6.1, May 2026 – DTU Fødevareinstituttet – <https://doi.org/10.11583/DTU.32312844>

## How the teacher finds it

```toml
[project.entry-points."ovos.teacher.data"]
food-dk = "ovos_teacher_data_food_dk:DATA"
```

`ovos_teacher_core.data.get("food-dk")` gives `path`, `file`, `license`,
`credit`, `name` and `langs` (da). The teachers pick
the numbers for the language it speaks, and says where they are from.

## Building the data

`tools/build.py` fetches the source and writes
`ovos_teacher_data_food_dk/data/food.json`; the docstring says how. Each food the teacher knows
is one chosen food in the source (its code is kept), so every number can be
traced back.

## Licence

The code (tools, package) is Apache-2.0 – see [LICENSE](LICENSE). The data
in `ovos_teacher_data_food_dk/data/` is CC BY 4.0 (DTU Fødevareinstituttet).
