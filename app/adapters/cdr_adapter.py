from datetime import datetime

from app.models.event import EiraEvent


class CDRAdapter:

    def translate(self, row):

        call_duration = int(row.get("Call Duration", 0) or 0)
        talk_duration = int(row.get("Talk Duration", 0) or 0)

        wait_duration = max(call_duration - talk_duration, 0)

        return EiraEvent(

            timestamp=datetime.strptime(
                row["Time"],
                "%Y-%m-%d %H:%M:%S"
            ),

            channel="VOICE",

            direction=row.get("Communication Type", ""),

            source=row.get("Caller Number", ""),

            destination=row.get("Callee Number", ""),

            status=row.get("Status", ""),

            call_duration=call_duration,

            talk_duration=talk_duration,

            wait_duration=wait_duration,

            interaction_type="CALL"

        )