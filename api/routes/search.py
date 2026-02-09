from fastapi import APIRouter
from api.schemas.search import SearchRequest
router = APIRouter()
from core.services.search_service import search_service

@router.post("/search/", tags=["Busqueda"])
async def post_search(search: SearchRequest):
    
    response = search_service(search.query, search.top_k)
    return response