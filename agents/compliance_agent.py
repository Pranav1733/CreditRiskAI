# compliance_agent.py
class ComplianceAgent:
    def __init__(self, data):
        """
        data: pandas DataFrame with risk_level and decision_explanation
        """
        self.data = data

    def check_compliance(self):
        """
        Simple rule-based compliance:
        - Flag High risk applications for manual review
        - Flag Medium risk if loan_amount > 25000
        """
        compliance_flags = []

        for index, row in self.data.iterrows():
            flag = None
            if row['risk_level'] == 'High':
                flag = "Manual Review Required"
            elif row['risk_level'] == 'Medium' and row['loan_amount'] > 25000:
                flag = "Check Loan Amount"
            else:
                flag = "Compliant"
            compliance_flags.append(flag)

        self.data['compliance_flag'] = compliance_flags
        return self.data
