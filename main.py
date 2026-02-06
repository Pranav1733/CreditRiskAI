from agents.ingestion_agent import IngestionAgent
from agents.risk_agent import CreditRiskAgent
from agents.decision_agent import DecisionAgent
from agents.compliance_agent import ComplianceAgent

def main():
    # Step 1: Load and validate data
    ingestion = IngestionAgent("data/sample_applications.csv")
    ingestion.load_data()
    ingestion.validate_data()
    df = ingestion.get_data()

    # Step 2: Calculate credit risk
    risk_agent = CreditRiskAgent(df)
    df_with_risk = risk_agent.calculate_risk()

    # Step 3: Generate AI reasoning
    decision_agent = DecisionAgent(df_with_risk)
    df_final = decision_agent.explain_decisions()

    # Step 4: Compliance checks
    compliance_agent = ComplianceAgent(df_final)
    df_compliant = compliance_agent.check_compliance()

    print("\nFinal Output with Compliance Flags:")
    print(df_compliant[['name','risk_level','decision_explanation','compliance_flag']])

if __name__ == "__main__":
    main()
