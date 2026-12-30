# Reproducing the finite checks

Python 3.10 or later, standard library. Run from the project root.

```sh
python3 verification/check.py
```

Integer enumeration compares the parity bound with a minimum weighted path cover for each record. Rows give L, w and success. The asymptotic order follows from the two independent inequalities.

Expected output, allowing rounding in the last digits where applicable

```text
2 1 0.5
2 2 0.75
3 2 0.4375
3 3 0.671875
4 4 0.64453125
5 6 0.7092393599450588
```

[Read the argument](../science/distance.md) · [Overview](../README.md)
