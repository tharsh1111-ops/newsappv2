from fastapi import FastAPI, HTTPException, Query, Request
from fastapi.responses import JSONResponse, HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from typing import Optional
from news_sources import get_all_sources, get_categories, get_sources_by_category, get_search_url

app = FastAPI(title="Newsappv2 API", version="1.0.0")

# Mount static files and templates
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")


@app.get("/", response_class=HTMLResponse)
def root(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


@app.get("/api")
def api_info():
    return {"message": "Welcome to Newsappv2 API", "version": "1.0.0"}


@app.get("/health")
def health_check():
    return JSONResponse(content={"status": "healthy"}, status_code=200)


@app.get("/api/sources")
def list_sources():
    """Get all available news sources organized by category."""
    return get_all_sources()


@app.get("/api/categories")
def list_categories():
    """Get list of available news source categories."""
    return {"categories": get_categories()}


@app.get("/api/sources/{category}")
def get_category_sources(category: str):
    """Get news sources for a specific category."""
    sources = get_sources_by_category(category)
    if not sources:
        raise HTTPException(status_code=404, detail=f"Category '{category}' not found")
    return {"category": category, "sources": sources}


@app.get("/api/search")
def search_news(
    category: str = Query(..., description="News source category"),
    source: str = Query(..., description="News source name"),
    query: str = Query("", description="Search query/keywords")
):
    """Build a search URL for a specific news source and query."""
    try:
        search_url = get_search_url(category, source, query)
        return {
            "category": category,
            "source": source,
            "query": query,
            "search_url": search_url
        }
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
