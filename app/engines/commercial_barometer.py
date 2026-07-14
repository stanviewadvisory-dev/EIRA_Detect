from dataclasses import dataclass


@dataclass
class CommercialMetrics:

    ciq: float
    cii: float
    civ: float
    cfi: float
    ilr: float

    enterprise_health: float
    observed_revenue: float
    intent_confidence: float
    revenue_opportunity: float
    revenue_exposure: float
    revenue_assurance: float
    

class CommercialBarometer:

    def compute(

        self,

        interactions,

        observations,

        severity_counts,

        observation_summary,

        friction_nodes,

        annual_revenue=15000000,

        coverage_months=12

            ):

        if interactions == 0:

            return CommercialMetrics(
                0,  # ciq
                0,  # cii
                0,  # civ
                0,  # cfi
                0,  # ilr
                0,  # enterprise_health
                0,  # observed_revenue
                0,  # intent_confidence
                0,  # revenue_opportunity
                0,  # revenue_exposure
                0   # revenue_assurance
            
            )

        successful = interactions - severity_counts["HIGH"] - severity_counts["CRITICAL"]

        abandoned = severity_counts["CRITICAL"]

        transfers = len(friction_nodes)

        repeats = max(0, observations - interactions)

        # --------------------
        # Customer Intent Quality
        # --------------------

        ciq = (
            (
                0.60 * (successful / interactions)
                +
                0.25 * (transfers / interactions)
                +
                0.15 * (1 - abandoned / interactions)
            ) * 100
        )

        # --------------------
        # Customer Intent Intensity
        # --------------------

        cii = min(
            100,
            ((observations + repeats) / interactions) * 100
        )

        # --------------------
        # Customer Intent Velocity
        # --------------------

        velocity_ratio = successful / interactions

        friction_penalty = (
            (
                severity_counts["MEDIUM"]
                +
                severity_counts["HIGH"] * 2
                +
                severity_counts["CRITICAL"] * 3
            )
            / interactions
        )

        civ = max(
            0,
            min(
                100,
                (velocity_ratio * 100) - (friction_penalty * 15)
            )
        )
        # --------------------
        # Customer Friction Index
        # --------------------

        weighted_friction = (
            severity_counts["LOW"] * 1
            +
            severity_counts["MEDIUM"] * 2
            +
            severity_counts["HIGH"] * 4
            +
            severity_counts["CRITICAL"] * 6
        )

        average_friction = weighted_friction / interactions

        cfi = min(
            100,
            average_friction * 15
        )

        # --------------------
        # Intent Leakage Risk
        # --------------------

        ilr = min(
            100,
            cfi * 0.70
            +
            (abandoned / interactions) * 30
        )

        # --------------------
        # Enterprise Health
        # --------------------

        enterprise_health = (
            0.30 * ciq
            +
            0.25 * cii
            +
            0.20 * civ
            +
            0.25 * (100 - ilr)
        )

        # --------------------
        # Revenue Under Observation
        # --------------------

        observed_revenue = (
            annual_revenue
            *
            (coverage_months / 12)
        )

        # --------------------
        # Exposure Factor
        # --------------------

        exposure_factor = (
            (
                cfi * 0.60
                +
                ilr * 0.40
            ) / 100
        )

        # --------------------
        # Intent Confidence
        # --------------------

        intent_confidence = (
            0.40 * ciq
            +
            0.35 * cii
            +
            0.25 * civ
        )

        # --------------------
        # Revenue Exposure
        # --------------------

        revenue_exposure = (
            observed_revenue
            *
            exposure_factor
        )

        # --------------------
        # Revenue Opportunity
        # --------------------

        revenue_opportunity = (
            revenue_exposure
            *
            (intent_confidence / 100)
        )

        # --------------------
        # Revenue Assurance
        # --------------------

        revenue_assurance = (
            observed_revenue
            -
            revenue_exposure
        )

        return CommercialMetrics(

            round(ciq,1),

            round(cii,1),

            round(civ,1),

            round(cfi,1),

            round(ilr,1),

            round(enterprise_health,1),

            round(observed_revenue,1),

            round(intent_confidence,1),

            round(revenue_opportunity),

            round(revenue_exposure),

            round(revenue_assurance),

         
        )