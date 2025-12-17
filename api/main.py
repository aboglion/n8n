from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import httpx
from bs4 import BeautifulSoup
from readability import Document
import trafilatura

app = FastAPI(title="API FastAPI Gateway", version="1.0")

class FetchRequest(BaseModel):
    url: str

class SearchRequest(BaseModel):
    query: str
    maxResults: int = 3

@app.post("/fetch")
async def fetch_site(data: FetchRequest):
    url = data.url
    try:
        async with httpx.AsyncClient(timeout=20) as client:
            resp = await client.get(url)
            html = resp.text

        doc = Document(html)
        title = doc.title()
        content = doc.summary()
        soup = BeautifulSoup(content, "html.parser")
        text = soup.get_text(separator="\n").strip()

        if not text:
            downloaded = trafilatura.extract(html)
            text = downloaded if downloaded else ""

        return {"title": title, "content": text, "url": url}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/search")
async def search_sites(data: SearchRequest):
    query = data.query
    max_results = data.maxResults
    search_url = f"http://searxng:8888/search?q={query}&format=json"

    try:
        async with httpx.AsyncClient(timeout=20) as client:
            resp = await client.get(search_url)
            search_data = resp.json()

        results_raw = search_data.get("results", [])[:max_results]

        results_processed = []
        for item in results_raw:
            try:
                page_url = item.get("url")
                async with httpx.AsyncClient(timeout=20) as client:
                    page_resp = await client.get(page_url)
                    html = page_resp.text

                doc = Document(html)
                title = doc.title()
                content = doc.summary()
                soup = BeautifulSoup(content, "html.parser")
                text = soup.get_text(separator="\n").strip()
                if not text:
                    downloaded = trafilatura.extract(html)
                    text = downloaded if downloaded else ""

                results_processed.append({
                    "title": title or item.get("title"),
                    "content": text,
                    "url": page_url
                })
            except:
                continue

        return {"query": query, "results": results_processed}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
