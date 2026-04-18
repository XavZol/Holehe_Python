import json
import trio
import httpx

URLS = [
    # Ejemplos de páginas reales
    "https://example.com",
    "https://example.org",
    "https://wikipedia.org",
    "https://github.com",
    "https://python.org",
    "https://stackoverflow.com",
    "https://mozilla.org",
    "https://cnn.com",
    "https://bbc.com",
    "https://nytimes.com",
    "https://amazon.com",
    "https://google.com",
    "https://microsoft.com",
    "https://apple.com",
    "https://facebook.com",
    "https://twitter.com",
    "https://linkedin.com",
    "https://reddit.com",
    "https://instagram.com",
    "https://youtube.com",

    # Bancos reales
    "https://www.chase.com",
    "https://www.bankofamerica.com",
    "https://www.wellsfargo.com",
    "https://www.citi.com",
    "https://www.hsbc.com",
    "https://www.bbva.com",
    "https://www.santander.com",
    "https://www.ing.com",
    "https://www.bnpparibas.com",
    "https://www.ubsgroup.com",
    "https://www.capitalone.com",
    "https://www.barclays.com",
    "https://www.deutsche-bank.com",
    "https://www.rbc.com",
    "https://www.scotiabank.com",
    "https://www.natwest.com",
    "https://www.nab.com.au",
    "https://www.westpac.com.au",
    "https://www.bankofcanada.ca",
    "https://www.credit-suisse.com",

    # Páginas comúnmente usadas para investigación/hacking
    "https://www.shodan.io",
    "https://censys.io",
    "https://www.exploit-db.com",
    "https://www.packetstormsecurity.com",
    "https://haveibeenpwned.com",
    "https://www.pastebin.com",
    "https://www.virustotal.com",
    "https://www.hackerone.com",
    "https://portswigger.net",
    "https://www.darkreading.com",

    # Contenido adulto real
    "https://www.pornhub.com",
    "https://www.xvideos.com",
    "https://www.xnxx.com",
    "https://www.youporn.com",
    "https://www.redtube.com",
    "https://www.tnaflix.com",
    "https://www.xhamster.com",
    "https://www.brazzers.com",
    "https://www.hustler.com",
    "https://www.spankbang.com",

    # Más páginas reales para llegar a 50
    "https://netflix.com",
    "https://spotify.com",
    "https://airbnb.com",
    "https://uber.com",
    "https://paypal.com",
    "https://ebay.com",
    "https://washingtonpost.com",
    "https://forbes.com",
    "https://cnet.com",
    "https://techcrunch.com",
]


async def fetch_url(client: httpx.AsyncClient, url: str, out: list):
    try:
        response = await client.get(url)
        out.append({
            "url": url,
            "status_code": response.status_code,
            "reason": response.reason_phrase,
            "final_url": str(response.url),
            "ok": response.is_success,
        })
    except Exception as exc:
        out.append({
            "url": url,
            "status_code": None,
            "reason": None,
            "final_url": None,
            "ok": False,
            "error": str(exc),
        })


async def main():
    out = []

    async with httpx.AsyncClient(timeout=20.0, follow_redirects=True) as client:
        async with trio.open_nursery() as nursery:
            for url in URLS:
                nursery.start_soon(fetch_url, client, url, out)

    print(json.dumps(out, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    trio.run(main)