# CineTools

An early-stage Python toolkit for independent filmmakers. Analyze plain-text Fountain screenplays without third-party dependencies.

## Usage

Python 3.9+:

```sh
python cinetools.py example.fountain
python -m unittest discover -s tests
```

Outputs JSON with scene headings, detected characters and dialogue word counts.

## Limitations

This prototype uses heuristics, not a complete Fountain parser. Uppercase action may be mistaken for character cues. Forced headings, dual dialogue and other advanced syntax are not supported yet.

## Contributing

Useful contributions include parser improvements, anonymized test fixtures, documentation and bug reports. Please include tests for behavior changes.
