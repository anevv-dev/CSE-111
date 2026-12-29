# CSE 111: Programming with Functions

Python coursework from BYU-Idaho.

## Featured: water pressure calculator

`water_flow.py` estimates the water pressure reaching a house from a water tower. You enter the tower and tank heights, the pipe lengths and the number of 90° bends, and it prints the pressure in kilopascals and psi.

The calculation is split into small functions, each covering one step, such as pressure gained from water height or lost through pipes and fittings. `test_water_flow.py` checks these functions with pytest.

### Run it

```bash
python water_flow.py
```

### Run the tests

```bash
pip install pytest
pytest test_water_flow.py
```

## Other programs

| File | What it does |
|---|---|
| `receipt.py` | Builds a store receipt with subtotal and sales tax from CSV files |
| `passwords-2.py` | Scores password strength against length, character types and a word list |
| `chemistry.py` | Calculates the molar mass and number of moles of a sample |
| `tire_volume.py` | Calculates the volume of a tyre from its dimensions |

`receipt.py`, `passwords-2.py` and `chemistry.py` need data or helper files that are not included in this repository (`products.csv`, `request.csv`, `wordlist.txt` and `formula.py`).
