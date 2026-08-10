import os
import sys


# Windkit reads these settings before falling back to interactive configuration.
os.environ.setdefault("WINDKIT_NAME", "test")
os.environ.setdefault("WINDKIT_EMAIL", "test@dtu.dk")
os.environ.setdefault("WINDKIT_INSTITUTION", "DTU Wind")

if sys.platform in {"darwin", "linux"}:
    os.environ.setdefault("PYWAKE_MULTIPROCESSING_START_METHOD", "forkserver")


def _disable_interactive_matplotlib():
    import matplotlib.pyplot as plt
    plt.switch_backend("Agg")


def pytest_addoption(parser):
    parser.addoption(
        "--no-show",
        action="store_true",
        default=False,
        help="disable interactive Matplotlib windows during tests",
    )


def pytest_configure(config):
    if config.getoption("--no-show"):
        _disable_interactive_matplotlib()
