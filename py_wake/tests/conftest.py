# Match the non-interactive Windkit setup used by CI.
import platformdirs
windkit_config = (
    platformdirs.user_config_path(
        appname="windkit", appauthor="DTU Wind Energy", roaming=True
    ) / "windkit.ini"
)
windkit_config.parent.mkdir(parents=True, exist_ok=True)
windkit_config.write_text("[user_data]\nname=test\nemail=test@dtu.dk\ninstitution=DTU Wind\n")


def _disable_interactive_matplotlib():
    import matplotlib
    import matplotlib.pyplot as plt
    matplotlib.use("Agg")
    plt.show = lambda *args, **kwargs: None


# Comment out if plotting is required for debugging in tests
_disable_interactive_matplotlib()
