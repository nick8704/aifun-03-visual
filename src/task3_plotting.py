import matplotlib
matplotlib.use("Agg")

import numpy as np
from matplotlib import pyplot as plt
from mpl_toolkits.mplot3d import Axes3D


def plot_1d(data):
    fig, ax = plt.subplots()
    ax.plot(data)
    ax.set_xlabel("Index")
    ax.set_ylabel("Value")
    ax.set_title("1D Line Plot")
    return fig


def plot_2d(x, y):
    fig, ax = plt.subplots()
    ax.scatter(x, y)
    ax.set_xlabel("X")
    ax.set_ylabel("Y")
    ax.set_title("2D Scatter Plot")
    return fig


def plot_3d(x, y, z):
    fig = plt.figure()
    ax = fig.add_subplot(111, projection="3d")
    ax.scatter(x, y, z)
    ax.set_xlabel("X")
    ax.set_ylabel("Y")
    ax.set_zlabel("Z")
    ax.set_title("3D Scatter Plot")
    return fig

if __name__ == '__main__':
    # Example data
    x = np.linspace(0, 10, 100)
    y = np.sin(x)
    z = np.cos(x)

    fig_1d = plot_1d(x)
    fig_1d.savefig("figs/task3_plotting_1d.png", bbox_inches="tight", dpi=150)
    plt.close(fig_1d)
    
    fig_2d = plot_2d(x, y)
    fig_2d.savefig("figs/task3_plotting_2d.png", bbox_inches="tight", dpi=150)
    plt.close(fig_2d)
        
    fig_3d = plot_3d(x, y, z)
    fig_3d.savefig("figs/task3_plotting_3d.png", bbox_inches="tight", dpi=150)
    plt.close(fig_3d)
