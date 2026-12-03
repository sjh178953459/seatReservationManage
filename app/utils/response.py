from typing import Any
from fastapi.responses import JSONResponse

# 成功响应返回
def seccess_response(
        data:Any = None,
        message:str = "seccess",
        code : int = 200
) -> JSONResponse:
    return JSONResponse(
        status_code = code,
        content={
            "code":code,
            "message":message,
            "data":data
        }
)

# 失败响应返回
def error_response(
        data:Any = None,
        message : str = "seccess",
        code:int = 200
) -> JSONResponse:
    return JSONResponse(
        status_code = code,
        content= {
            "code":code,
            "message":message,
            "data":data
        }
    )