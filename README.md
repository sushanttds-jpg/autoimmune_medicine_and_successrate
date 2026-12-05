# Autoimmune Medicine Success Rates

A Python visualization comparing reported success rates of 20 medicines used for autoimmune conditions (such as lupus and rheumatoid arthritis), grouped by drug class: DMARDs, biologics, JAK inhibitors, corticosteroids, immunosuppressants and antimalarials.

![Medicine success rate charts](medicine_visualization.png)

## What it shows

One figure with six panels:

1. Success rate of each medicine
2. Medicines sorted by success rate
3. How many medicines fall in each drug class
4. Spread of success rates within each class (box plot)
5. All medicines as a scatter, with biologics highlighted
6. Average success rate per class

## About the data

The success rates are approximate figures gathered for learning purposes. They are not taken from one cited clinical source, they mix different conditions and trial definitions of "success", and they should not be used for any medical decision.

## How to run

```bash
pip install matplotlib numpy
python autoimmune_medicines_success_rate.py
```

The charts open in a window; `medicine_visualization.png` is a saved copy of that figure.

## Tech stack

Python 3, Matplotlib, NumPy

## Motivation

Built to better understand autoimmune conditions and the people living with them every day.
