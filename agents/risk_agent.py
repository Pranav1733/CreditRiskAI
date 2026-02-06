# risk_agent.py
class CreditRiskAgent:
    def __init__(self, data):
        """
        data: pandas DataFrame from ingestion agent
        """
        self.data = data

    def calculate_risk(self):
        """
        Simple rule-based risk scoring:
        - Low: credit_score >= 700 and income/liabilities ratio >= 3
        - Medium: credit_score 650-699 or income/liabilities ratio 2-3
        - High: credit_score < 650 or income/liabilities ratio < 2
        """
        risk_list = []

        for index, row in self.data.iterrows():
            ratio = row['income'] / (row['liabilities'] + 1)  # avoid divide by zero
            score = row['credit_score']

            if score >= 700 and ratio >= 3:
                risk = "Low"
            elif 650 <= score < 700 or 2 <= ratio < 3:
                risk = "Medium"
            else:
                risk = "High"

            risk_list.append(risk)

        self.data['risk_level'] = risk_list
        return self.data
