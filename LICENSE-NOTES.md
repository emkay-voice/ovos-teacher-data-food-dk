# Licence notes – Frida

*What we know about the licence of the data, and where we found it. Not
legal advice. Checked 2026-12-10.*

**Source:** The Danish Food Composition Database (Frida), version 6.1, May
2026 – DTU Fødevareinstituttet (National Food Institute, Technical University
of Denmark). <https://doi.org/10.11583/DTU.32312844>

**Licence:** CC BY 4.0 – <https://creativecommons.org/licenses/by/4.0/>

**Credit (attribution) used everywhere the numbers are shown or said:**

> Næringsindhold fra Fødevaredatabanken (Frida), version 6.1, maj 2026, DTU
> Fødevareinstituttet (CC BY 4.0).

## What we know

* DTU publishes the database's dataset on DTU Data (data.dtu.dk) as
  *The Danish Food Composition Database, version 6.1* (published 9 June
  2026). Its file list says: `FCDB_6.1_Dataset.xlsx – CC-BY 4.0` and
  `FCDB_6.1_Dataset.ods – CC-BY 4.0`; the documentation PDFs are
  © Technical University of Denmark 2026 and are **not** used here.
* The dataset's own *Readme* sheet says the same: "The dataset is published
  under the open source license CC-BY 4.0", and asks that data is never
  copied without clear source information. Its suggested reference is "The
  Danish Food Composition Database (http://fcdb.fooddata.dk), version 6.1,
  May 2026, The Food Institute, Technical University of Denmark".
* Before version 6.1 the website only said the data was free to use with a
  clear acknowledgement, with no open licence – that is why this package had
  no data until now.
* The Danish texts and graphics on frida.fooddata.dk are not part of the
  dataset and are not copied.

## What is in the package

Only the numbers per 100 g for the foods the teachers use (`tools/build.py`
lists them with their FoodID, so every number can be traced back), converted
to the units the teachers say them in. Nothing is changed apart from the
units and rounding to two decimals, which counts as an adaptation under CC BY
4.0 and is said here.

## If you are the data owner

If we have misread your terms, or you would like the credit worded
differently, please open an issue on
<https://github.com/emkay-voice/ovos-teacher-data-food-dk/issues> or write to the
emkay-voice maintainers. We will change it or take the data down at once.
