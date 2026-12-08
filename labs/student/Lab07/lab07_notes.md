# Lab 07 notes

## In class

Our plan in plain language

- 

My prediction from the POMM time series

- East change and evidence
- North change and evidence

My calculation

- Dates used
- East change in mm
- North change in mm
- How I checked the result

## At home · The full POMM record

- File and reference frame - `Lab07/data/POMM.NA.tenv3`, North America plate fixed frame (`NA`), IGS20 24-hour final solutions.
- Parsed date range and observation count - `1999-08-22` to `2026-11-14`, 9,654 daily solutions.
- One text field I checked against the DataFrame Row 1 in the raw `.tenv3` file matches the first DataFrame row
- East and north values on 27 September 2004 after subtracting the reference position - `0.0` mm and `0.0` mm
- A feature clearer in the zoom - sudden jump of the north position on the day of the earhtquake which is less visible on full graph
- Exported CSV header and first and last date - Header: `date,east_mm,north_mm`; first and last date:2004-07 and 2007-01

| Comparison between 27 and 29 September | East change (mm) | North change (mm) |
|---|---:|---:|
| Class CSV |-37.706 | 10.535 |
| Full NGL download |-37,71 | 10,54|

How closely do the two estimates agree? If they differ, what do the source rows show?  - they are the same if we round up the Class CSV part 

Optional, 0 points. When does rapid motion after the earthquake become hard to distinguish from the later trend?
