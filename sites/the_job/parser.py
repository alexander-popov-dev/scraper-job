import json
import logging

from dateutil.parser import parse
from parsel import Selector

from abstract.parser import BaseParser
from core.dto import JobDTO
from core.exceptions import ParsingError
from core.utils import kyiv_to_utc

logger = logging.getLogger(__name__)


class Parser(BaseParser):
    """Parses job listings from the Djinni HTML response."""

    BASE_URL = 'https://thejob.tech/jobs'
    JOB_LIST_XPATH = '//script[@id="__NUXT_DATA__"]/text()'

    def parse(self, content: str) -> list[JobDTO]:
        """Extract job listings from the Djinni HTML page."""

        json_data = json.loads(content)
        jobs = []


        for item in json_data["data"]:

            try:
                jobs.append(JobDTO(
                    url=f'{self.BASE_URL}/{item["slug"]}',
                    title=item['title'],
                    description=item['summary'],
                    salary=f'{item.get("salaryMin") or "0"} - {item.get("salaryMin") or "0"}',
                    company=item['companyName'],
                    city=item['countryName'],
                    published_at=kyiv_to_utc(parse(item['updatedAt'])),
                ))
            except Exception as e:
                raise ParsingError(f'[TheJob] Parsing error: {e}')

        return jobs

    @staticmethod
    def _get_or_default(value: str | None, default: str = '-') -> str:
        """Return the stripped value or a default string if None."""
        return value.strip() if value else default
