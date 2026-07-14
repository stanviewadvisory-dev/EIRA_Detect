class StrategicAnalysis:

    def generate(self, snapshot, ai):

        return {

            "condition": ai["condition"],

            "outlook": ai["outlook"],

            "confidence": ai["confidence"],

            "findings": ai["findings"],

            "priorities": ai["priorities"],

            "primary_hotspot": ai.get("primary_hotspot")

        }