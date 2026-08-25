# Python Surname Record Filter

A command-line program that reads records in `numeric ID, full name` format and prints the IDs whose surname sorts alphabetically after a supplied word. Comparisons are case-insensitive, and matching IDs are returned in numeric order.

Blank lines are ignored. Malformed lines produce an error that identifies the line number.

## Requirements

Python 3.10 or later. No third-party packages are required.

## Run

```sh
python surname_filter.py sample_records.csv king
```

With the bundled sample, this prints IDs `101`, `104`, and `106`.

Run the tests with:

```sh
python -m unittest -v
```
