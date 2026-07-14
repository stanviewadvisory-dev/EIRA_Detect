from datetime import datetime

from app.models.eio import EnterpriseInteractionObject


class YeastarAdapter:

    def _duration_to_seconds(self, value):
        """
        Converts:
            17
            "17"
            "00:00:17"
            ""
        into seconds.
        """

        if value is None or value == "":
            return 0

        value = str(value).strip()

        if ":" in value:
            try:
                h, m, s = map(int, value.split(":"))
                return h * 3600 + m * 60 + s
            except ValueError:
                return 0

        try:
            return int(value)
        except ValueError:
            return 0

    def _parse_timestamp(self, value):

        value = str(value).strip()

        formats = [

            "%Y-%m-%d %H:%M:%S",

            "%d/%m/%Y %H:%M",

            "%d/%m/%Y %H:%M:%S",

            "%d-%m-%Y %H:%M",

            "%d-%m-%Y %H:%M:%S",

        ]

        for fmt in formats:

            try:
                return datetime.strptime(value, fmt)

            except ValueError:
                pass

        raise ValueError(f"Unsupported timestamp format: {value}")

    def translate(self, row):

        call_duration = self._duration_to_seconds(
            row.get("Call Duration")
        )

        talk_duration = self._duration_to_seconds(
            row.get("Talk Duration")
        )

        wait_duration = max(call_duration - talk_duration, 0)

        return EnterpriseInteractionObject(

            timestamp=self._parse_timestamp(
                row.get("Time", "")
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