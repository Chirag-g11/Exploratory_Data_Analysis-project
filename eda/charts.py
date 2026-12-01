"""Small helper: turn a matplotlib figure into a base64 string for HTML."""
import base64
import io
import matplotlib
matplotlib.use("Agg")  # no GUI window needed
import matplotlib.pyplot as plt


def fig_to_base64(fig):
    buf = io.BytesIO()
    fig.savefig(buf, format="png", bbox_inches="tight", dpi=90)
    plt.close(fig)
    return base64.b64encode(buf.getvalue()).decode("utf-8")
