from abstract.http_client import BaseHTTPClient
from abstract.scraper import BaseScraper
from clients.curl_client import CurlClient
from core.dto import ResponseDTO, SiteDTO


class Scraper(BaseScraper):
    """Fetches Python job listings from The Job."""
    QUERY = """query 
    UserJobSearch($requestVariables: UserJobSearchV1Request!, $includeUpworkNowJobDetails: Boolean = false) { 
        search { 
            universalSearchNuxt { 
                userJobSearchV1(request: $requestVariables) { 
                    paging { 
                        total 
                        offset 
                        count
                    }
                facets {
                    jobType {
                        key
                        value
                    }
                workload{
                    key
                    value
                }
                clientHires{
                    key
                    value
                }
                durationV3{
                    key
                    value
                }
                amount {
                    key
                    value
                }
                contractorTier {
                    key
                    value
                }
                contractToHire {
                    key
                    value
                }
                paymentVerified: payment {
                    key
                    value
                }
                proposals {
                    key 
                    value
                }
                previousClients {
                    key
                    value
                }
            }
            results {
                id
                title
                description
                relevanceEncoded
                ontologySkills {
                    uid
                    parentSkillUid
                    prefLabel
                    prettyName: 
                    prefLabel 
                    freeText 
                    highlighted
                }
                isSTSVectorSearchResult
                applied
                upworkHistoryData {
                    client {
                        paymentVerificationStatus
                        country
                        totalReviews
                        totalFeedback
                        hasFinancialPrivacy
                        totalSpent {
                            isoCurrencyCode
                            amount
                        }
                    }
                    freelancerClientRelation {
                        lastContractRid
                        companyName
                        lastContractTitle
                    }
                }
                hiringNow @include(if: $includeUpworkNowJobDetails)
                jobTile {
                    job {
                        id
                        ciphertext: cipherText
                        jobType
                        weeklyRetainerBudget
                        hourlyBudgetMax
                        hourlyBudgetMin
                        hourlyEngagementType
                        contractorTier
                        sourcingTimestamp
                        createTime
                        publishTime
                        enterpriseJob
                        personsToHire
                        premium
                        totalApplicants
                        hourlyEngagementDuration {
                            rid
                            label
                            weeks
                            mtime
                            ctime
                        }
                        fixedPriceAmount {
                            isoCurrencyCode
                            amount
                        }
                        fixedPriceEngagementDuration {
                            id
                            rid
                            label
                            weeks
                            ctime
                            mtime
                        }
                    }
                }
            }
        }
    }
}
}"""
    PAYLOAD = {
        "query": QUERY,
        "variables": {
            "requestVariables": {
                "userQuery": "scraping",
                "sort": "recency",
                "highlight": True,
                "paging": {
                    "offset": 0,
                    "count": 10
                },
                "hiringNow": False
            },
            "includeUpworkNowJobDetails": True
        }
    }
    HEADERS = {
        'content-type': 'application/json',
        # 'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) '
        #               'AppleWebKit/537.36 (KHTML, like Gecko) '
        #               'Chrome/158.0.0.0 Safari/537.36',
    }

    def __init__(self, site_config: SiteDTO, client: BaseHTTPClient | None = None):
        super().__init__(site_config, client=client or CurlClient())

    def _request(self) -> ResponseDTO:
        """Send a GET request to The Job job listings page."""
        if self._site_config.authorization:
            self.HEADERS['authorization'] = self._site_config.authorization
        if self._site_config.cookie:
            self.HEADERS['Cookie'] = self._site_config.cookie

        return self._client.fetch(
            method="POST",
            url=self._site_config.url,
            headers=self.HEADERS,
            json=self.PAYLOAD,
            impersonate="chrome"
        )
