import matplotlib.pyplot as plt

def plots(x, y, x_label='x', y_label='y', title=None, legend=None,
                   save_path=None, show=True):
    """Plot two lists and return (fig, ax).
    Raises ValueError if lengths differ.
    """
    if len(x) != len(y):
        raise ValueError("x and y must have the same length")
    fig, ax = plt.subplots(figsize=(7, 5))
    ax.plot(x, y, marker='o', linestyle='-')
    ax.set_xlabel(x_label)
    ax.set_ylabel(y_label)
    if title:
        ax.set_title(title)
    if legend:
        ax.legend([legend])
    ax.grid(True)
    fig.tight_layout()
    if save_path:
        fig.savefig(save_path, dpi=150)
    if show:
        plt.show()
    return fig, ax