from abstract.http_client import BaseHTTPClient
from abstract.scraper import BaseScraper
from clients.curl_client import CurlClient
from core.dto import ResponseDTO, SiteDTO


class Scraper(BaseScraper):
    """Fetches Python job listings from The Job."""

    HEADERS = {
        'accept': '*/*',
        'sec-ch-ua-full-version-list': '"Chromium";v="158.0.8127.108", '
                                       '"Not.A/Brand";v="24.0.0.0", '
                                       '"Google Chrome";v="158.0.8127.108"',
        # 'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) '
        #               'AppleWebKit/537.36 (KHTML, like Gecko) '
        #               'Chrome/158.0.0.0 Safari/537.36',
    }

    def __init__(self, site_config: SiteDTO, client: BaseHTTPClient | None = None):
        super().__init__(site_config, client=client or CurlClient(proxy=site_config.proxy))

    def _request(self) -> ResponseDTO:
        """Send a GET request to The Job job listings page."""

        return self._client.fetch(self._site_config.url, headers=self.HEADERS, impersonate="safari270_ios")
