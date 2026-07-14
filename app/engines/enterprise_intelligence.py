from dataclasses import dataclass


@dataclass
class EnterpriseSnapshot:

    client: str

    period: str

    enterprise_health: float

    ciq: float

    cii: float

    civ: float

    cfi: float

    ilr: float

    revenue_exposure: float

    revenue_opportunity: float

    annual_revenue: float

    hotspots: list

    observations: list

    class EnterpriseIntelligenceEngine:

    def analyse(self, snapshot: EnterpriseSnapshot):

        # ----------------------------
        # Enterprise Health
        # ----------------------------

        if snapshot.enterprise_health >= 80:
            health_status = "excellent"
            health_risk = (
                "The enterprise is operating efficiently with low commercial resistance."
            )

        elif snapshot.enterprise_health >= 60:
            health_status = "stable"
            health_risk = (
                "The enterprise remains commercially healthy although operational friction is beginning to affect customer progression."
            )

        else:
            health_status = "under pressure"
            health_risk = (
                "Enterprise performance has deteriorated sufficiently to create measurable commercial exposure requiring executive intervention."
            )

        # ----------------------------
        # Customer Intent
        # ----------------------------

        intent_analysis = (
            f"Customer Intent Quality currently stands at {snapshot.ciq:.1f}% while "
            f"Customer Intent Intensity measures {snapshot.cii:.1f}%. "
            f"Customer Intent Velocity has reduced to {snapshot.civ:.1f}%, "
            f"suggesting that customers continue entering the enterprise but are "
            f"progressing through operational processes more slowly than expected."
        )

        # ----------------------------
        # Commercial Friction
        # ----------------------------

        friction_analysis = (
            f"The Commercial Friction Index is currently {snapshot.cfi:.1f}% "
            f"with Intent Leakage Risk measured at {snapshot.ilr:.1f}%. "
            f"This indicates that operational inefficiencies are preventing a "
            f"portion of customer intent from successfully converting into "
            f"commercial outcomes."
        )

        # ----------------------------
        # Revenue
        # ----------------------------

        revenue_analysis = (
            f"EIRA estimates approximately "
            f"US${snapshot.revenue_exposure:,.0f} of revenue is currently "
            f"commercially exposed during the observed period while "
            f"US${snapshot.revenue_opportunity:,.0f} remains potentially "
            f"recoverable through operational optimisation."
        )

        # ----------------------------
        # Hotspots
        # ----------------------------

        hotspot_text = ""

        if snapshot.hotspots:

            hotspot = snapshot.hotspots[0]

            hotspot_text = (
                f"The highest concentration of enterprise friction was "
                f"observed within '{hotspot['node']}', indicating this "
                f"operational area should receive immediate management review."
            )

        else:

            hotspot_text = (
                "No dominant operational hotspot was identified during the observation period."
            )

        # ----------------------------
        # Prediction
        # ----------------------------

        if snapshot.enterprise_health < 60:

            prediction = (
                "If current enterprise behaviour continues, Commercial Friction "
                "is expected to increase while Revenue Exposure expands over "
                "future reporting periods."
            )

        else:

            prediction = (
                "Provided current operational improvements are maintained, "
                "Enterprise Health should remain stable with gradual reduction "
                "in customer intent leakage."
            )

        # ----------------------------
        # Executive Recommendations
        # ----------------------------

        recommendations = [

            "Prioritise remediation of the highest friction enterprise node.",

            "Review unanswered and abandoned customer interactions.",

            "Improve first-contact resolution across customer channels.",

            "Reduce customer transfer frequency where operationally possible.",

            "Continue monitoring Customer Intent Velocity as an early indicator of commercial deterioration."

        ]

        # ----------------------------
        # Executive Summary
        # ----------------------------

        summary = (
            f"EIRA has assessed the enterprise as commercially {health_status}. "
            f"{health_risk} "
            f"Customer demand remains measurable although operational friction "
            f"is reducing conversion efficiency. Executive attention should "
            f"focus on enterprise bottlenecks, customer progression and revenue "
            f"assurance initiatives."
        )

        return {

            "executive_summary": summary,

            "health_analysis": health_risk,

            "intent_analysis": intent_analysis,

            "friction_analysis": friction_analysis,

            "revenue_analysis": revenue_analysis,

            "hotspot_analysis": hotspot_text,

            "prediction": prediction,

            "recommendations": recommendations

        } 