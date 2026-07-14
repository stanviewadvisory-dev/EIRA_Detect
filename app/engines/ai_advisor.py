class AIAdvisor:

    def analyse(self, metrics, observations, hotspots):

        findings = []
        priorities = []

        # ----------------------------
        # Enterprise Condition
        # ----------------------------

        if metrics.enterprise_health >= 80:

            condition = "Healthy"

            findings.append(
                f"The Enterprise Health Score of {metrics.enterprise_health:.1f}% "
                f"indicates that the organisation is preserving customer intent effectively. "
                f"Operational processes are generally supporting commercial progression, "
                f"although continuous monitoring is recommended to sustain performance."
            )

        elif metrics.enterprise_health >= 60:

            condition = "Watch"

            findings.append(
                f"The Enterprise Health Score of {metrics.enterprise_health:.1f}% "
                f"shows that commercial performance remains acceptable; however, "
                f"operational resistance is beginning to reduce customer progression. "
                f"Without intervention this trend may increase commercial leakage."
            )

        else:

            condition = "Critical"

            findings.append(
                f"The Enterprise Health Score has declined to {metrics.enterprise_health:.1f}%, "
                f"indicating material deterioration in customer journey performance. "
                f"Immediate executive attention is recommended to prevent further revenue erosion."
            )

        # ----------------------------
        # Customer Intent
        # ----------------------------

        findings.append(
            f"Customer Intent Quality (CIQ) is {metrics.ciq:.1f}% while "
            f"Commercial Friction Index (CFI) is {metrics.cfi:.1f}%. "
            f"This indicates that customer demand remains present, but a measurable "
            f"portion of that intent is failing to progress efficiently through "
            f"enterprise processes."
        )

        # ----------------------------
        # Intent Leakage
        # ----------------------------

        if metrics.ilr > 20:

            findings.append(
                f"Intent Leakage Risk has reached {metrics.ilr:.1f}%. "
                f"Without intervention the enterprise is likely to experience "
                f"continued loss of commercially valuable customer interactions."
            )

            priorities.append(
                "Reduce unanswered, abandoned and delayed customer journeys."
            )

        # ----------------------------
        # Commercial Friction
        # ----------------------------

        if metrics.cfi > 30:

            findings.append(
                f"The Commercial Friction Index of {metrics.cfi:.1f}% suggests "
                f"that operational bottlenecks are slowing customer progression "
                f"through key enterprise processes."
            )

            priorities.append(
                "Review operational workflows at the highest-friction enterprise nodes."
            )

        # ----------------------------
        # Revenue
        # ----------------------------

        findings.append(
            f"The Commercial Barometer estimates approximately "
            f"US${metrics.revenue_exposure:,.0f} of revenue is currently exposed "
            f"during the observed reporting period. "
            f"The recoverable commercial opportunity is estimated at "
            f"US${metrics.revenue_opportunity:,.0f}."
        )

        if metrics.revenue_exposure > metrics.revenue_opportunity:

            priorities.append(
                "Prioritise operational optimisation before investing in expansion."
            )

        # ----------------------------
        # Enterprise Hotspot
        # ----------------------------

        if hotspots:

            node = hotspots[0]

            findings.append(
                f"The primary enterprise friction hotspot is {node['node']}. "
                f"This operational node currently contributes the highest concentration "
                f"of customer resistance and should receive immediate management attention."
            )

            priorities.append(
                f"Investigate enterprise node {node['node']}."
            )

        # ----------------------------
        # Outlook
        # ----------------------------

        if metrics.enterprise_health >= 80 and metrics.ilr < 10:
            outlook = "Positive"

        elif metrics.enterprise_health >= 60:
            outlook = "Stable"

        else:
            outlook = "Negative"

        priorities.append(
            "Continue monitoring enterprise trends to detect emerging behavioural patterns."
        )

        confidence = "High"

        
        return {

            "condition": condition,
            "outlook": outlook,
            "confidence": confidence,
            "findings": findings,
            "priorities": priorities

        }