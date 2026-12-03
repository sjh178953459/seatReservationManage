from fastapi import Query

def pageination(
        page : int = Query(1,ge=1,description="页码"),
        limit : int = Query(1,ge=1,le=10,description="每页条数")
):
    return {
        "offset" : (page - 1)*limit,
        "page" : page,
        "limit" : limit
    }