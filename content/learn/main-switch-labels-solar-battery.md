---
title: Main switch labels for solar and battery: naming that matches the shutdown procedure
seo_title: Main switch labels for solar and battery | Solarlabel
description: The six standard main switch and isolator names for a solar or battery install, where each label goes, and the mismatches that fail inspection.
summary: A solar or battery install needs the standard switch names — MAIN SWITCH (GRID), MAIN SWITCH (INVERTER), MAIN SWITCH (ALTERNATIVE), MAIN SWITCH (INDEPENDENT), MAIN ISOLATOR (GRID) and ISOLATOR (GRID INPUT) — and every switch label must use exactly the same wording as the shutdown procedure.
category: Switchboard labels
date: 2026-12-08
updated: 2026-12-08
---

## The rule in one line

AS/NZS 4777.1:2024 clause 6.3 lists the signs and switch labels for the switchboard an inverter energy system connects to, and AS/NZS 5033:2021 clause 5.7 requires that **all labelling of devices is consistent with the terminology used in the shutdown procedure**. The wording is fixed — you are not free to invent your own switch names.

## The six standard names

These are the names from AS/NZS 4777.1:2024 as listed in SAA Labelling Support – Grid-connected Systems v1.2:

| Label | Fitted on |
|---|---|
| MAIN SWITCH (GRID) | The grid main switch, where the inverter connects to the main switchboard |
| MAIN SWITCH (INVERTER) | The main switch for the IES supplementary supply |
| MAIN ISOLATOR (GRID) | Main isolator of a distribution board the inverter connects to |
| MAIN SWITCH (ALTERNATIVE) | Main switch for the IES alternative supply, such as battery backup |
| MAIN SWITCH (INDEPENDENT) | Main switch for the IES independent supply |
| ISOLATOR (GRID INPUT) | Overcurrent device for the independent inverter a.c. input port |

“Mains” or “normal” may be used instead of “grid”, so MAIN SWITCH (MAINS) is acceptable. What is not acceptable is a name that appears nowhere in the list.

## Why the shutdown procedure sets the vocabulary

The shutdown procedure has to sit adjacent to and be visible from the equipment, and it has to name the devices to be operated. If the procedure says to open **MAIN SWITCH (INVERTER SUPPLY)** and the switch itself is labelled **MAIN SWITCH (INVERTER)**, an electrician arriving in an emergency sees two different devices that may or may not be the same one. That is the failure the clause is written to prevent.

The cheapest way to get this right: write the shutdown procedure first, then copy the device names out of it onto the switch labels — character for character, including the brackets.

## Where the labels actually go

- **Grid main switch** at the main switchboard: MAIN SWITCH (GRID).
- **Inverter supply** at the same board: MAIN SWITCH (INVERTER).
- **Battery backup circuit** at the board that carries the backup loads: MAIN SWITCH (ALTERNATIVE).
- **Independent supply**, where the inverter is not connected to the grid: MAIN SWITCH (INDEPENDENT).
- **Sub-board fed by the inverter**: MAIN ISOLATOR (GRID) on the board's main isolator.
- **Independent inverter a.c. input port**: ISOLATOR (GRID INPUT).

On a battery system, the same logic applies to the d.c. side: the battery and PV array d.c. isolators each need a label that matches the name used in the procedure.

## Mismatches we see in artwork

- Procedure says MAIN SWITCH (INVERTER SUPPLY), switch label says MAIN SWITCH (INVERTER).
- Invented names such as MAIN SWITCH (SUBSTITUTE) or MAIN SWITCH (SOLAR) that do not appear in the standard.
- Spelling: **ISOLATER**, **ISOLATTOR**, **DE_ENERGIZE**, **OGG GRID**.
- One label for two physically separate switches.
- The switch is labelled but the shutdown procedure is missing, so the labels have nothing to be consistent with.

## In our kits

The [Grid label kit (56 pcs)](/kits/grid-pv-label-kit.html) includes main switch labels for grid, inverter, alternative and other supplies, plus the isolator labels and the shutdown / energise label with a signature line. The [Battery label kit (33 pcs)](/kits/battery-bess-label-kit.html) adds alternative supply, battery supply and backup circuit labels, with two shutdown procedures. If your naming differs from ours, [custom kits](/custom-label-kits.html) are printed to your exact wording from 100 sets.

## Checklist before you print

1. Shutdown procedure written and approved.
2. Every device named in it has a matching label, spelled identically.
3. Standard names used, not invented ones.
4. Labels fitted on or beside the device they name, not grouped in one corner.
5. Wording re-checked after any design change — a renamed switch means a reprinted procedure.

## FAQ

### What are the standard main switch names for a solar install?

MAIN SWITCH (GRID), MAIN SWITCH (INVERTER), MAIN SWITCH (ALTERNATIVE), MAIN SWITCH (INDEPENDENT), MAIN ISOLATOR (GRID) and ISOLATOR (GRID INPUT), per AS/NZS 4777.1:2024 clause 6.3. Mains or normal may replace grid.

### Can I use my own switch names if they are clearer?

No. The names come from the standard, and the shutdown procedure and the device labels must match each other. Clearer wording that is not in the standard creates a mismatch an inspector will pick up.

### Does a battery-only system need main switch labels?

Yes, wherever there is a switchboard with an alternative or independent supply, the board needs the matching main switch label and a shutdown procedure that uses the same names.

### Who is responsible if the names do not match?

The installer is responsible for compliance on site. A factory can only print what is approved, so check the wording on the proof against your shutdown procedure before you sign it off.
