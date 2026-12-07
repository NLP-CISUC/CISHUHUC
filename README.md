# CISHUHUC
CISUC participation on the HUHU Shared Task.

## How to run

We recommend using [`uv`](https://docs.astral.sh/uv/):

```bash
uv sync
uv run jupyter lab
```

We have two jupyter notebooks: `HUHU-IberLEF-2023-study.ipynb`, containing the preliminary study before the release of the test data, and `HUHU-IberLEF-2023-final-runs.ipynb` which builds our final submission results.

Our study results are in `predictions/study/`, while our final predictions on the official test set are in `predictions/final/`. Our submission files are in `results/`.

## Get the data

We recommend accessing [HUHU's official webpage](https://sites.google.com/view/huhuatiberlef23) and contacting the organizers to obtain the data.

In this project, we expect two files within a `data/` folder: `train.csv`, with columns `index`, `tweet`, and `humor` as its first 3 columns, and `test.csv`, with two columns (`index`, `tweet`).

## How to cite

```bibtex
@inproceedings{InacioGoncaloOliveira2023a,
  title         = {Attempting to {{Recognize Humor}} via {{One-Class Classification}}},
  booktitle     = {Proceedings of the {{Iberian Languages Evaluation Forum}} ({{IberLEF}} 2023)},
  author        = {In{\'a}cio, Marcio Lima and Gon{\c c}alo Oliveira, Hugo},
  year          = 2023,
  month         = sep,
  publisher     = {CEUR-WS.org},
  address       = {Ja\'en},
  series        = {CEUR Workshop Proceedings},
  volume        = 3496,
  url           = {https://ceur-ws.org/Vol-3496/huhu-paper4.pdf}
}
```
