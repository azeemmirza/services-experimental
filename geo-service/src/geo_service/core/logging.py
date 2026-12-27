import logging


def configure_logging(level: str) -> None:
    logging.basicConfig(level=level, format="%(asctime)s %(levelname)s %(name)s: %(message)s")
    # RequestLogMiddleware already logs each request.
    logging.getLogger("uvicorn.access").disabled = True
