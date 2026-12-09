# ovos-teacher-data-food-dk

What is in the food – energy, protein, fat, carbohydrate, fibre, sugar,
vitamins and minerals per 100 g – from **Frida** (Denmark), packed
as a data package for Emkay's
[Cooking Teacher](https://github.com/emkay-voice/ovos-skill-cooking-teacher).

> **No data yet.** We are waiting for the data owner's answer on the licence – see [LICENSE-NOTES.md](LICENSE-NOTES.md). The teacher uses another country's numbers until then.

The data is not ours. It keeps its own licence (Not yet known – asked DTU Fødevareinstituttet), so it lives
here, apart from the Apache-2.0 teacher code. See
[LICENSE-NOTES.md](LICENSE-NOTES.md) for what we know about the licence.

## Credit

Næringsindhold fra Frida fooddata.dk, DTU Fødevareinstituttet.

Source: Frida fooddata.dk, DTU Fødevareinstituttet (National Food Institute, Technical University of Denmark) – <https://frida.fooddata.dk>

## How the teacher finds it

```toml
[project.entry-points."ovos.teacher.data"]
food-dk = "ovos_teacher_data_food_dk:DATA"
```

`ovos_teacher_core.data.get("food-dk")` gives `path`, `file`, `license`,
`credit`, `name` and `langs` (da). The Cooking Teacher picks
the numbers for the language it speaks, and says where they are from.

## Building the data

`tools/build.py` fetches the source and writes
`ovos_teacher_data_food_dk/data/food.json`; the docstring says how. Each food the teacher knows
is one chosen food in the source (its code is kept), so every number can be
traced back.

## Licence

The code (tools, package) is Apache-2.0 – see [LICENSE](LICENSE). The data
in `ovos_teacher_data_food_dk/data/` is Not yet known – asked DTU Fødevareinstituttet.
