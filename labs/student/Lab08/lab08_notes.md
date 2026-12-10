# Lab 08 notes

## In class

- POMM arrow direction and the signs that support it
- How I checked the station location match
- CAND's missing comparison date and how the map shows it

## Homework

### D. Fault trace

- What could appear if I plotted all fault rows as one line - Plotting the entire table with a single `plt.plot()` call connects every point sequentially as one continuous line. Because the fault trace is divided into separate `segment_id` pieces, this would draw false straight lines bridging the gaps between disconnected segments
- Two stations near the fault, their signed offsets, and how their directions compare 
 `POMM` (southwest of the fault, at `east_km = -1.66`, `north_km = 2.21`): `delta_east_mm = -37.706` and `delta_north_mm = 10.535`. The negative East component and positive North component indicate movement toward the northwest
 `MIDA` (northeast of the fault, at `east_km = 0.11`, `north_km = 2.44`): `delta_east_mm = 22.872` and `delta_north_mm = -45.379`. The positive East component and negative North component indicate movement toward the southeast

Because `POMM` has `(-, +)` offsets while `MIDA` has `(+, -)` offsets, the two stations moved in nearly opposite directions 

### E. Date arguments

- One error I got from a date test and what caused it
error: --before must be earlier than --after. - it occured because our input date for before was a later date than our after input date
### F. Compare the runs

| Run | Usable offsets | POMM East (mm) | POMM North (mm) | CAND status |
|---|---:|---:|---:|---|
| Standard | | -37.706|  10.535 |comparison unavailable|
| Later | |-50.581 |23.194 | ok |

- Change in POMM's signed offsets and what happened to the arrow length - east: 12,875 north: 12,659 the arow became bigger
- Which CAND observations explain its status in each run - there is no data for the after date in the standard run ----> 2004.09.29 does not exist that's why its status is `comparison unavailable`
- Extra period of motion included in the later comparison - The later run includes the additional five-day period from September 29 to October 4, 2004, which captures continued postseismic motion
