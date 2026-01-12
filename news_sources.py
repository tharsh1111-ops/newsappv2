"""News sources mapping with search URL templates."""

from typing import Dict

NEWS_SOURCES: Dict[str, Dict[str, str]] = {
    "Global Agencies": {
        "Reuters": "https://www.reuters.com/site-search/?query={query}",
        "Associated Press": "https://apnews.com/search?q={query}",
        "AFP": "https://www.afp.com/en/search/site/{query}",
        "Xinhua": "https://search.news.cn/?lang=en&q={query}",
        "TASS": "https://tass.com/search?q={query}",
    },
    "United States": {
        "CNN": "https://www.cnn.com/search?q={query}",
        "ABC News": "https://abcnews.go.com/search?searchtext={query}",
        "NPR": "https://www.npr.org/search?query={query}",
        "The New York Times": "https://www.nytimes.com/search/?query={query}",
        "The Washington Post": "https://www.washingtonpost.com/newssearch/?query={query}",
    },
    "United Kingdom": {
        "BBC": "https://www.bbc.co.uk/search?q={query}",
        "The Guardian": "https://www.theguardian.com/search?q={query}",
        "The Telegraph": "https://www.telegraph.co.uk/search.html?queryText={query}",
        "Sky News": "https://news.sky.com/search?q={query}",
    },
    "Europe": {
        "Der Spiegel": "https://www.spiegel.de/suche/?suchbegriff={query}",
        "Le Monde": "https://www.lemonde.fr/recherche/?search_keywords={query}",
        "El País": "https://elpais.com/buscador/?q={query}",
    },
}


def get_all_sources() -> Dict[str, Dict[str, str]]:
    """Return the complete news sources mapping."""
    return NEWS_SOURCES


def get_categories() -> list[str]:
    """Return list of available categories."""
    return list(NEWS_SOURCES.keys())


def get_sources_by_category(category: str) -> Dict[str, str]:
    """Return sources for a specific category."""
    return NEWS_SOURCES.get(category, {})


def get_search_url(category: str, source: str, query: str) -> str:
    """Build search URL for a given source and query."""
    sources = NEWS_SOURCES.get(category, {})
    template = sources.get(source)
    if not template:
        raise ValueError(f"Source '{source}' not found in category '{category}'")
    return template.format(query=query)
