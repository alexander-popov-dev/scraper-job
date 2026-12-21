from curl_cffi.requests import impersonate

from abstract.http_client import BaseHTTPClient
from abstract.scraper import BaseScraper
from clients.curl_client import CurlClient
from core.dto import ResponseDTO, SiteDTO


class Scraper(BaseScraper):
    """Fetches Python remote job listings from Work.ua."""

    def __init__(self, site_config: SiteDTO, client: BaseHTTPClient | None = None):
        super().__init__(site_config, client=client or CurlClient(proxy=site_config.proxy))

    def _request(self) -> ResponseDTO:
        """Send a GET request to the Work.ua job listings page."""
        headers = {
            'accept': '*',
            'accept-language': 'en-US,en;q=0.9',
            'cache-control': 'max-age=0',
            'priority': 'u=0, i',
            'sec-ch-ua': '"Google Chrome";v="155", "Chromium";v="155", "Not^(A:Brand";v="24"',
            'sec-ch-ua-mobile': '?0',
            'sec-ch-ua-platform': '"Windows"',
            'sec-fetch-dest': 'document',
            'sec-fetch-mode': 'navigate',
            'sec-fetch-site': 'same-origin',
            'sec-fetch-user': '?1',
            'upgrade-insecure-requests': '1',
        }
        return self._client.fetch(url=self._site_config.url, headers=headers, impersonate="safari270_ios")
