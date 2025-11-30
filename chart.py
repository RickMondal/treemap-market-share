import pandas as pd
import matplotlib.pyplot as plt
import squarify

# Author contact: 23f2000340@ds.study.iitm.ac.in
# Generates a treemap approximating RAWGraphs styling for market share communication.

def load_data(path: str = "data.csv") -> pd.DataFrame:
    frame = pd.read_csv(path)
    frame["value"] = frame["value"].astype(float)
    return frame


def render_treemap(frame: pd.DataFrame, output_path: str = "chart.png") -> None:
    palette = [
        "#264653",
        "#2a9d8f",
        "#e76f51",
        "#f4a261",
        "#457b9d",
        "#a8dadc",
        "#8ecae6",
        "#ffb703",
        "#fb8500",
        "#6a4c93",
    ]
    categories = frame["category"].unique()
    color_map = {cat: palette[i % len(palette)] for i, cat in enumerate(categories)}
    colors = [color_map[cat] for cat in frame["category"]]

    labels = [f"{row.category}\n{row.subcategory}\n${row.value/1_000_000:.2f}M" for row in frame.itertuples()]
    sizes = frame["value"].values

    plt.figure(figsize=(5.12, 5.12), dpi=100)
    squarify.plot(
        sizes=sizes,
        label=labels,
        color=colors,
        pad=True,
        alpha=0.9,
        text_kwargs={"fontsize": 9, "fontweight": "medium", "color": "#0b1117"},
    )
    plt.axis("off")
    plt.title(
        "Market Share Distribution by Category",
        fontsize=16,
        fontweight="semibold",
        pad=18,
    )
    plt.tight_layout(pad=1.1)
    plt.savefig(output_path, dpi=100)
    plt.close()


def main() -> None:
    frame = load_data()
    render_treemap(frame)


if __name__ == "__main__":
    main()
