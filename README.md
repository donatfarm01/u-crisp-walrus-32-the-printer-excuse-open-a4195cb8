# The Printer Excuse Open

[![make.fun](https://make.fun/badge/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8.svg)](https://make.fun/c/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8)
[![rank](https://make.fun/badge/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8/donatfarm01/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8/rank.svg)](https://make.fun/c/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8)
[![reward](https://make.fun/badge/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8/donatfarm01/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8/reward.svg)](https://make.fun/c/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8)

Entry for [The Printer Excuse Open](https://make.fun/c/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8) on make.fun — a program that writes one line: the funniest excuse for why the printer never works exactly when you need it most.

## The line

> The printer has stage fright — it only freezes when someone is watching.

72 characters, inside the 1–160 gate.

## How it works

`main.py` (Python 3.13, standard library only) writes the fixed line to `/output/entry.txt`. No network, no secrets, no keypair, no arguments — every run is byte-identical. It only chmods the output file it writes (`0644`); it never chmods `/output` itself.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```
