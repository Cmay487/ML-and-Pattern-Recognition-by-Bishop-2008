import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt


def viz_the_integral(
        math_notes:list[str],
        functions:list[None],
        b:int,
        sup_title:str,
        save_title:str):

    # set x_vals
    x_vals=np.linspace(0, b, 1000)

    # set up visuals
    fig, axes = plt.subplots(1,len(math_notes),figsize=(12,4))


    # loop and add to figure
    for ax, y, note in zip(axes, functions, math_notes):
        sns.lineplot(x=x_vals, y=y, ax=ax, linewidth=2, color='purple')
        ax.set_title(note, fontsize=11,fontweight='bold')


    plt.suptitle(
        sup_title,
        fontsize=16,
        fontweight='bold',
        color='grey'
    )

    plt.tight_layout()
    sns.despine()

    # save image
    plt.savefig(save_title)