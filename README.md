# Market Share Treemap Visualization

Treemap communicating categorical market share distribution for executive reporting.

## Contents

- `data.csv` &mdash; Hierarchical dataset of categories, subcategories, and market values.
- `chart.png` &mdash; Treemap visual sized at 512×512 pixels.
- `chart.py` &mdash; Script used to recreate the visualization.

## Reproduce the chart

```bash
python -m venv .venv
source .venv/bin/activate
pip install pandas matplotlib squarify
python chart.py
```

## Contact

For questions, email 23f2000340@ds.study.iitm.ac.in.
