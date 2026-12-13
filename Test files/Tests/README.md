# Gantry marking tests

[Experimental record](../../docs/testing/README.md) · [Startup precautions](../../docs/GETTING_STARTED.md) · [Serial parser](../../docs/SERIAL_PROTOCOL.md)

These scripts drive the physical gantry. They are historical test procedures, separate from the offline C++ simulations. They assume a marking tool, a fixed sheet and a measured paper-contact Z. The 50 mm lift is hard-coded. Check travel limits and clearance with the installed fixture before considering any run.

| Script | Requested pattern |
| --- | --- |
| [gantry_20mm.py](gantry_20mm.py) | X and Y from 20 through 200 mm, 20 mm spacing. 100 marks. |
| [gantry_10mm.py](gantry_10mm.py) | X and Y from 20 through 210 mm, 10 mm spacing. 400 marks. |
| [gantry_random.py](gantry_random.py) | Five fixed targets repeated five times. |
| [gantry_random_homing.py](gantry_random_homing.py) | Same 25 marks, with HOME before each mark. |
| [gantry_diff_direction.py](gantry_diff_direction.py) | Five positions per axis at 20, 60, 100, 140 and 180 mm. Re-home and approach each from four boundary directions at 0 or 220 mm. |
| [grantry_run_all.py](grantry_run_all.py) | Runs the above sequence on one connection. Requests contact Z once and prompts for sheet changes. The extra **r** in the filename is intentional here. |

The repeated targets are (35, 70), (75, 190), (120, 110), (165, 45) and (205, 175) mm. The scripts use Python 3, pyserial and [serial_config.py](serial_config.py). Several import readline.

**Compatibility warning.** The grid and direction scripts send some `GOTO` lines with doubled spaces. The final Mega parser looks for the first two separators, so this can shift or zero fields. The scripts sleep briefly and drain available output without waiting for every completion. Verify command formatting and timing offline before using these scripts with the final firmware. The earlier [5 mm script](../gantry_repeat_test.py) has its own hard-coded heights. No physical script is a dry run.
