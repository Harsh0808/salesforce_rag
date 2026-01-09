from app.salesforce.client import SalesforceClient

class KnowledgeAPI:
    def __init__(self):
        self.client = SalesforceClient()

    def fetch_articles(self):
        soql = "SELECT Id, Title,FAQ_Answer__c,FAQ_Question__c FROM Knowledge__kav"
        print("Executing SOQL:", soql)

        records = self.client.query(soql)

        print("Fetched records:", records)
        print("Record count:", len(records))

        return records