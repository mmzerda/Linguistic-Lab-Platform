# Arabic Linguistic Lab — experimental prototype

Exploratory Python code for Arabic Unicode processing and incomplete Linux input-device integration. This repository is not a validated morphological analyzer or a production-ready application.

## Contents

- `constants.py`: selected Unicode character groups.
- `patterns.py`: experimental regular expressions.
- `main.py`: draft Linux input-device integration.
- Docker configuration and accompanying project material.

## Limitations

The entry point imports modules under `core` that are absent from this repository. The pattern module also refers to an absent package path. The application cannot be considered runnable from this checkout alone.

The character classifications are experimental computational conventions, not established linguistic or theological conclusions. No comparative accuracy claims are made about other libraries.

Do not grant input-device access or run deployment configurations without reviewing permissions and implementation.

## Validation plan

Define input/output contracts, resolve missing modules, document dependencies, and add reference-based Unicode tests before reporting results.

This repository is exploratory work, distinct from the Itqan community's Munajjam audio-alignment project.
