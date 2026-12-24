# Erratum App smoke fixtures

This public repository contains a small, synthetic Python project for rehearsing GitHub App installations and pull request reviews. The `main` branch provides a clean baseline for test pull requests.

Run the fixture with Python 3.10 or later.

```sh
python3 -B -m unittest -v
```

Keep test changes synthetic. Put one intentional behavior change in each rehearsal pull request so the review and expected result are easy to compare.
