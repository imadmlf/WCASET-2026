# Synthetic data

`profiles/` contains 78 deterministic evaluation profiles (11,232 rows) partitioned by benchmark and seed. `synthetic_profile_manifest.csv` indexes each profile. The data notebook reproduces all partitions via `evidence/export_partitions.py` after generating the full CSV.

| Column | Meaning |
|---|---|
| benchmark | Baseline fixed/multi, V1 fixed/multi, V2 fixed/standard/hard |
| scenario | Disturbance family |
| seed | Profile generator seed (999 fixed, 1001–1003 multi) |
| step | 0–143 |
| time_h | Time in hours, 5-minute spacing |
| T_out | Outdoor temperature, °C |
| Np | Occupancy proxy, fractional values permitted |
| Q_solar | Solar forcing proxy, not measured heat flux or PV power |
| T_ref | Temperature reference, °C |

![Example standard and hard synthetic profiles](synthetic_profiles_example.png)

There is no measured data or indoor-temperature column: indoor temperature is generated during policy rollouts. Training profiles are created on demand by the historical notebooks, not all exported here.

`nb03_profiles/`: 22 additional evaluation profiles (3,168 rows) from the restored NB03 original generator. Together with the legacy profiles, 100 evaluation profiles / 14,400 rows. The PID tuning script creates 21 separate calibration profiles on demand.
