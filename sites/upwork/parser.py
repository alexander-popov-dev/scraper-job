import json
import logging

from dateutil.parser import parse

from abstract.parser import BaseParser
from core.dto import JobDTO
from core.exceptions import ParsingError
from core.utils import kyiv_to_utc

logger = logging.getLogger(__name__)


class Parser(BaseParser):
    """Parses job listings from the Djinni HTML response."""

    BASE_URL = 'https://www.upwork.com/jobs'

    def parse(self, content: str) -> list[JobDTO]:
        """Extract job listings from the Djinni HTML page."""

        json_data = json.loads(content)
        jobs = []


        for item in json_data["data"]['search']['universalSearchNuxt']['userJobSearchV1']['results']:
            job = item["jobTile"]["job"]
            client = item['upworkHistoryData']['client']
            try:
                jobs.append(JobDTO(
                    url=f'{self.BASE_URL}/{item["title"]}_{job["ciphertext"]}',
                    title=item["title"],
                    description=item['description'],
                    salary=f'{job["jobType"]}: {job.get("hourlyBudgetMax") or "0"} - {job.get("hourlyBudgetMin") or "0"}',
                    company=f"{client['paymentVerificationStatus']} {client['totalFeedback']}",
                    city=client['country'],
                    published_at=kyiv_to_utc(parse(job['publishTime'])),
                ))
            except Exception as e:
                raise ParsingError(f'[TheJob] Parsing error: {e}')

        return jobs

    @staticmethod
    def _get_or_default(value: str | None, default: str = '-') -> str:
        """Return the stripped value or a default string if None."""
        return value.strip() if value else default
