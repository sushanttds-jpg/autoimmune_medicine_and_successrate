# Autoimmune Medicine Success Rates

[![CI](https://github.com/sushanttds-jpg/autoimmune_medicine_and_successrate/actions/workflows/ci.yml/badge.svg)](https://github.com/sushanttds-jpg/autoimmune_medicine_and_successrate/actions)

A Python visualization comparing reported success rates of 20 medicines used for autoimmune conditions (such as lupus and rheumatoid arthritis), grouped by drug class: DMARDs, biologics, JAK inhibitors, corticosteroids, immunosuppressants and antimalarials.

![Medicine success rate charts](medicine_visualization.png)

## What it shows

One figure with four panels, using one colour per drug class throughout:

1. Every medicine, sorted by success rate
2. How many medicines are in each class
3. Average success rate per class
4. The individual medicines behind each class average

Two classes (corticosteroids and antimalarials) have only one medicine, so their "average" is just that medicine.

## About the data

The success rates are approximate figures gathered for learning purposes. They are not taken from one cited clinical source, they mix different conditions and trial definitions of "success", and they should not be used for any medical decision.

The medicines and their success rates are in [`medicines.csv`](medicines.csv), so you can read or edit them without touching the code. Treat them as unverified: moving them into a CSV made them easier to inspect, not better sourced.

## How to run

```bash
pip install -r requirements.txt
python autoimmune_medicines_success_rate.py
```

The script saves `medicine_visualization.png`, prints a per-class summary, and then opens the charts in a window. To skip the window, run it with `MPLBACKEND=Agg python autoimmune_medicines_success_rate.py`.

To run the tests:

```bash
python -m unittest discover tests
```

## Tech stack

Python 3, Matplotlib

## Motivation

Built to better understand autoimmune conditions and the people living with them every day.
