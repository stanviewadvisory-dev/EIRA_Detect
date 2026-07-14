from dataclasses import dataclass


@dataclass
class EnterpriseObservation:

    code: str

    severity: str

    commercial_risk: str

    explanation: str

    recommendation: str