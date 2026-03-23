import logging


def setup_logging(
    level: int = logging.INFO,
    to_console: bool = True,
    to_file: bool = False,
    log_file: str = "app.log",
) -> None:
    handlers: list[logging.Handler] = []

    formatter = logging.Formatter(
        fmt="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    if to_console:
        console_handler = logging.StreamHandler()
        console_handler.setFormatter(formatter)
        handlers.append(console_handler)

    if to_file:
        file_handler = logging.FileHandler(log_file)
        file_handler.setFormatter(formatter)
        handlers.append(file_handler)

    logging.basicConfig(level=level, handlers=handlers)


logger = logging.getLogger("beer_api")
setup_logging()
