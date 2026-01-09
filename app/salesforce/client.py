import requests
from app.config import SALESFORCE_BASE_URL, SALESFORCE_ACCESS_TOKEN

class SalesforceClient:
    def __init__(self):
        self.headers = {
            "Authorization": f"Bearer {SALESFORCE_ACCESS_TOKEN}"
        }

    def query(self, soql: str):
        url = f"{SALESFORCE_BASE_URL}/services/data/v59.0/query"

        print("URL:", url)
        print("SOQL:", soql)
        print("TOKEN (first 10 chars):", SALESFORCE_ACCESS_TOKEN[:10])

        resp = requests.get(url, headers=self.headers, params={"q": soql})

        print("STATUS:", resp.status_code)
        print("RAW RESPONSE:", resp.text)

        resp.raise_for_status()
        return resp.json().get("records", [])