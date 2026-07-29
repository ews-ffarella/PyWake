import os
import sys


# Windkit reads these settings before falling back to interactive configuration.
os.environ.setdefault("WINDKIT_NAME", "test")
os.environ.setdefault("WINDKIT_EMAIL", "test@dtu.dk")
os.environ.setdefault("WINDKIT_INSTITUTION", "DTU Wind")

if sys.platform in {"darwin", "linux"}:
    os.environ.setdefault("PYWAKE_MULTIPROCESSING_START_METHOD", "forkserver")


def _disable_interactive_matplotlib():
    import matplotlib
    import matplotlib.pyplot as plt
    matplotlib.use("Agg")
    plt.show = lambda *args, **kwargs: None


# Comment out if plotting is required for debugging in tests
_disable_interactive_matplotlib()
