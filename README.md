# seedrate

Estimate seed mass after germination and field-establishment allowances.

![Python](https://img.shields.io/badge/Python-3.9%2B-blue) ![MIT](https://img.shields.io/badge/license-MIT-green) ![Dependencies](https://img.shields.io/badge/dependencies-none-brightgreen)

<p align="center"><img src="assets/activity.svg" alt="seed quantity estimator" width="520"></p>

## Quick start

```bash
python3 main.py
```

Example:

```bash
python3 main.py --area 120 --rate 3.5 --germination 0.9 --establishment 0.8
```

No API key, network connection, or third-party package is required. Results are printed as JSON.

## Self-test

```bash
python3 main.py --self-test
```

## Assumptions

Outputs are estimates from a simplified model. Verify product specifications, applicable standards, and site conditions before using results for real-world work.

## Contributing

Issues and focused pull requests are welcome. Keep the tool dependency-free and add a reproducible self-test for behavior changes.
