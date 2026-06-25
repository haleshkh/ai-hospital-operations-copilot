from fastapi import Header, HTTPException

from app.utils.jwt_handler import (
    verify_token
)


def get_current_user(
    authorization: str = Header(None)
):

    if not authorization:

        raise HTTPException(
            status_code=401,
            detail="Token Missing"
        )

    token = authorization.replace(
        "Bearer ",
        ""
    )

    try:

        payload = verify_token(token)

        return payload

    except:

        raise HTTPException(
            status_code=401,
            detail="Invalid Token"
        )