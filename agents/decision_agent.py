# decision_agent.py
import subprocess

class DecisionAgent:
    def __init__(self, data):
        """
        data: pandas DataFrame with risk_level column
        """
        self.data = data

    def call_ollama(self, prompt):
        """
        Call Ollama CLI locally
        """
        result = subprocess.run(
            ["ollama", "run", "llama3", "--prompt", prompt],
            capture_output=True,
            text=True
        )
        return result.stdout.strip()

    def explain_decisions(self):
        """
        Generate reasoning for each application using local Ollama LLM
        """
        explanations = []

        for index, row in self.data.iterrows():
            prompt = f"""
You are a financial expert evaluating a loan application.
The applicant has the following profile:
Name: {row['name']}
Income: {row['income']}
Liabilities: {row['liabilities']}
Credit Score: {row['credit_score']}
Loan Amount: {row['loan_amount']}
Risk Level: {row['risk_level']}

Explain in simple terms why this application should be approved, rejected, or reviewed manually.
"""
            explanation = self.call_ollama(prompt)
            explanations.append(explanation)

        self.data['decision_explanation'] = explanations
        return self.data
