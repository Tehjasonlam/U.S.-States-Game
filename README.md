# U.S. States Game

A interactive geography quiz game where you guess all 50 U.S. states. Correct guesses are labeled directly on a map of the United States.

## How to Play

1. Run `main.py`
2. A blank U.S. map appears with a text input prompt
3. Type the name of any U.S. state and press Enter
4. If correct, the state name appears on the map at its location
5. Keep guessing until you get all 50 states
6. Type **Exit** at any time to quit — a `Missed States.csv` file will be saved with all the states you didn't guess

## Requirements

- Python 3
- `turtle` (standard library)
- `pandas`

Install dependencies:

```bash
pip install pandas
```

## Project Files

| File | Description |
|------|-------------|
| `main.py` | Main game script |
| `blank_states_img.gif` | Blank U.S. map used as the game background |
| `50_states.csv` | State names with x/y coordinates for map placement |
| `Missed States.csv` | Generated on exit — lists states you didn't guess |

## Running the Game

```bash
python main.py
```
