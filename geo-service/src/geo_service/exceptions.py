from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse


class AppError(Exception):
    """Base for errors that are reported to the client."""

    status_code = 500

    def __init__(self, detail: str):
        super().__init__(detail)
        self.detail = detail


class NotFoundError(AppError):
    """The record named in the URL does not exist."""

    status_code = 404


class ConflictError(AppError):
    """The change conflicts with data that already exists."""

    status_code = 409


class InvalidReferenceError(AppError):
    """The request body refers to a record that is missing or does not fit."""

    status_code = 422


async def handle_app_error(_request: Request, error: AppError) -> JSONResponse:
    return JSONResponse({"detail": error.detail}, status_code=error.status_code)


def register_exception_handlers(app: FastAPI) -> None:
    app.add_exception_handler(AppError, handle_app_error)
