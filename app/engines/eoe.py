from app.models.eio import EnterpriseInteractionObject
from app.models.observation import EnterpriseObservation


class EnterpriseObservationEngine:

    def analyse(self, interaction: EnterpriseInteractionObject):

        observations = []

        #
        # Rule 1
        # No Answer
        #
        if interaction.status.upper() == "NO ANSWER":

            observations.append(

                EnterpriseObservation(

                    code="MISSED_CONTACT",

                    severity="HIGH",

                    commercial_risk="Potential Revenue Leakage",

                    explanation="Customer attempted contact but no engagement occurred.",

                    recommendation="Review staffing and routing."

                )

            )

        #
        # Rule 2
        #
        if interaction.talk_duration == 0:

            observations.append(

                EnterpriseObservation(

                    code="ZERO_TALK",

                    severity="HIGH",

                    commercial_risk="Customer Intent Not Stewarded",

                    explanation="No customer conversation took place.",

                    recommendation="Investigate abandoned or unanswered calls."

                )

            )

        #
        # Rule 3
        #
        if 0 < interaction.talk_duration < 20:

            observations.append(

                EnterpriseObservation(

                    code="SHORT_ENGAGEMENT",

                    severity="MEDIUM",

                    commercial_risk="Incomplete Customer Engagement",

                    explanation="Conversation duration was unusually short.",

                    recommendation="Review call quality and agent handling."

                )

            )

        #
        # Rule 4
        #
        if interaction.wait_duration > 120:

            observations.append(

                EnterpriseObservation(

                    code="LONG_WAIT",

                    severity="HIGH",

                    commercial_risk="Queue Friction",

                    explanation="Customer experienced extended waiting.",

                    recommendation="Review queue performance."

                )

            )

        return observations