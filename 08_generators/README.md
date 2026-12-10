# Python Generators

This folder contains my hands-on Python practice with generators and lazy iteration.

The examples use chai orders and refill scenarios to understand how generators produce values one at a time and maintain their execution state.

## Chapter-wise Practice

| File | Concepts Covered |
|---|---|
| `01_basics.py` | Generator functions, `yield`, and retrieving values using `next()` |
| `02_infinite_gen.py` | Infinite generators using `while True` and maintaining generator state |
| `03_send_generators.py` | Sending values into generators using `send()` |
| `04_close_gen.py` | `yield from`, combining generators, exception handling, and closing generators using `close()` |

## What I Practised

- Creating generator functions using `yield`.
- Retrieving generated values using `next()`.
- Understanding lazy evaluation and generator state.
- Creating infinite generators.
- Sending values into generators using `send()`.
- Delegating iteration using `yield from`.
- Closing generators using `close()`.

## Learning Goal

Understand how Python generators work, how they preserve execution state, and how they help process values one at a time without creating an entire collection in memory.

These are hands-on exercises from my Python learning journey.
