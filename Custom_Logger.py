import logging


def custom_logger(logger_name, file_name):
    """Create A Custom Logger That Prints WARNINGS And Above To The Terminal;
    And, Logs INFO And Above To The file_name Specified (Create It Too If Doesn't Exist)
    Note: It Is A Best Practice To End file_name With .log"""
    logger = logging.getLogger(logger_name)
    logger.setLevel(logging.DEBUG)
    logger.propagate = False
    if not logger.handlers:
        formatter = logging.Formatter(
            "%(asctime)s | %(name)-10s | %(levelname)-8s | %(message)s",
            datefmt="%Y / %b / %a /%H / %M",
        )
        console_handler = logging.StreamHandler()
        console_handler.setLevel(logging.WARNING)
        console_handler.setFormatter(formatter)

        file_handler = logging.FileHandler(file_name)
        file_handler.setLevel(logging.INFO)
        file_handler.setFormatter(formatter)

        logger.addHandler(console_handler)
        logger.addHandler(file_handler)
    return logger
