# Residential-load-profiles
Processed, aggregated residential load profiles for EV charging and phase-switching simulations: 20 matched 72-hour scenarios and one continuous 180-day scenario. Includes data documentation and validation scripts; excludes raw household records and personal identifiers.

## Data documentation

# Processed aggregate residential-load inputs

Only processed, scenario-adapted fixed residential active-power demand is included. EV charging and individual household records are excluded.

## Contents

- `data/nominal_72h_loads.csv`: 20 matched 72-hour cases, 288 intervals each (5,760 rows).
- `data/continuous_180d_loads.csv`: one continuous 180-day stream (17,280 rows).
- `scenario_manifest.csv`: synthetic simulation labels, random seeds and durations.
- `data_dictionary.csv`: fields and units.
- `metadata.json`: exact processing formula and scope.
- `verify_data.py`: standard-library verification script.
- `checksums.sha256`: file integrity hashes.

Time step: 15 minutes. Power: kW. The simulation starts at noon. Time fields are relative/modelled. Energy (kWh) equals the sum of total_residential_kw multiplied by 0.25. Simulation seeds and scenario labels are experimental parameters.

Daily profiles are averaged across 12 sampled profiles per phase/day, normalized, aligned, blended with a modelled residential archetype, clipped and scaled to phase demands. 

Names, addresses, meter/customer/account identifiers, source dates, source row indices, household-level sequences and vehicle/session records are not included. Only adapted phase-aggregate demand is released. 

Run `python verify_data.py` to check hashes, allowed files and fields, row counts, time sequences and phase totals. The exported inputs were checked against archived representative 72-hour demands and the shared 180-day experiment input fingerprint.
