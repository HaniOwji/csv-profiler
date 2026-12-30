# csv-profiler

A small command-line tool that profiles a CSV file and writes a cleaned copy of it.

## What it does
- **Profile** (`profile.csv`): one row per column, with the column's data type, count, unique values, most frequent value, mean, standard deviation, min, quartiles, max, missing values and % missing.
- **Clean** (`clean.csv`): drops rows that are completely empty and exact duplicate rows. Use `--no-dedup` to keep the duplicates.

## Install
```bash
git clone https://github.com/HaniOwji/csv-profiler
cd csv-profiler
pip install .
```

## Usage
```bash
csv-profiler examples/sample.csv
# or, without installing:
PYTHONPATH=src python -m csv_profiler examples/sample.csv
```

Options:
| Option | Default | Meaning |
|---|---|---|
| `--profile PATH` | `profile.csv` | Where to save the profile |
| `--out PATH` | `clean.csv` | Where to save the cleaned data |
| `--no-dedup` | off | Keep duplicate rows |

## Example
`examples/sample.csv` has 5 rows, with one duplicate and some missing values. The profile shows, for example:

| column | dtype | count | mean | missing | missing_pct |
|---|---|---|---|---|---|
| id | float64 | 4 | 2.0 | 1 | 20.0 |
| age | float64 | 3 | 26.0 | 2 | 40.0 |

The cleaned file has 4 rows, because the duplicate is removed.

## Tests
```bash
pip install pytest
python -m pytest
```

## Project structure
```
src/csv_profiler/
  core.py      profile_csv() and clean_csv()
  cli.py       command-line arguments
  __main__.py  enables python -m csv_profiler
examples/      sample CSV
tests/         unit tests
```

## License
MIT
