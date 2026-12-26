import matplotlib.pyplot as plt
from IPython import display

plt.ion()

fig, ax = plt.subplots(figsize=(5, 3))

def plot(scores, mean_scores):
    ax.clear()
    ax.set_title('Training...')
    ax.set_xlabel('Number of Games')
    ax.set_ylabel('Score')
    ax.plot(scores, label='Score')
    ax.plot(mean_scores, label="Mean Score")
    ax.set_ylim(ymin=0)
    ax.legend()
    ax.grid(True)
    fig.canvas.draw()
    fig.canvas.flush_events()
    plt.pause(0.1)