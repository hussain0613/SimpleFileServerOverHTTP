import os

from fastapi import HTTPException, Request

from settings import settings


async def restrict_access_request(request: Request) -> None:
    path = request.query_params.get("path")
    dir_path = request.query_params.get("dir_path")

    return await restrict_access(path, dir_path)


async def restrict_access(path: str | None = None, dir_path: str | None = None) -> None:
    """
    Stops access to any directory outside the shared directory.
    Raises 403 if `path` or `dir_path` query params are not under the shared directory. 
    """
    shared_dir = os.path.realpath(settings.shared_directory)
    full_path = os.path.realpath(os.path.join(shared_dir, path.lstrip("/\\"))) if path else None
    full_dir_path = os.path.realpath(os.path.join(shared_dir, dir_path.lstrip("/\\"))) if dir_path else None

    if full_path and os.path.commonpath([shared_dir, full_path]) != shared_dir:
        raise HTTPException(
            status_code = 403,
        )
    if full_dir_path and os.path.commonpath([shared_dir, full_dir_path]) != shared_dir:
        raise HTTPException(
            status_code = 403
        )
