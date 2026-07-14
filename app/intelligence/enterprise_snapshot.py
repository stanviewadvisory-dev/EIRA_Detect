from dataclasses import dataclass
from typing import Dict, List


@dataclass
class EnterpriseSnapshot:
    """
    Snapshot of the enterprise immediately after
    Commercial Barometer completes.

    This becomes the input to the Strategic Analysis engine.
    """

    client: str
    period: str
    source: str

    interactions: int
    observations: int

    enterprise_health: float

    ciq: float
    cii: float
    civ: float
    cfi: float
    ilr: float

    annual_revenue: float
    observed_revenue: float

    revenue_exposure: float
    revenue_opportunity: float
    revenue_assurance: float

    severity_counts: Dict

    observation_summary: Dict

    hotspots: List