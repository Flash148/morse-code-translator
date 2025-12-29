# Morse Code Translator

A Python command-line application that converts text input into Morse code.

## Features
- Converts letters A–Z and numbers 0–9 to Morse code
- Handles spaces as word separators (`/`)
- Replaces unknown characters with `?`
- Includes unit tests using Python's `unittest` framework

## Example
Input:
HELLO WORLD

Output:
.... . .-.. .-.. --- / .-- --- .-. .-.. -..

## Running the program
```bash
python morse.py

## Running the tests
python -m unittests -v
