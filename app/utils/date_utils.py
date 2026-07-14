import re
from calendar import monthrange
from datetime import datetime

MONTHS = {
    "jan": 1,
    "feb": 2,
    "mar": 3,
    "apr": 4,
    "may": 5,
    "jun": 6,
    "jul": 7,
    "aug": 8,
    "sep": 9,
    "oct": 10,
    "nov": 11,
    "dec": 12
}


def get_coverage_months(period: str):
    """
    Returns the number of months represented by the observation period.
    """

    if not period:
        return 12

    text = period.lower()

    if "q1" in text or "q2" in text or "q3" in text or "q4" in text:
        return 3

    matches = re.findall(
        r"(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)",
        text
    )

    if len(matches) == 1:
        return 1

    if len(matches) >= 2:

        start = MONTHS[matches[0]]
        end = MONTHS[matches[-1]]

        if end >= start:
            return end - start + 1

        return (12 - start + 1) + end

    return 12


def get_period_window(period: str):
    """
    Returns the start and end datetime for the selected observation period.
    Example:
        Jan 2026
        Jan-Mar 2026
        Q2 2026
    """

    if not period:
        return None, None

    text = period.lower()

    year_match = re.search(r"20\d{2}", text)

    year = int(year_match.group()) if year_match else datetime.now().year

    if "q1" in text:
        return (
            datetime(year, 1, 1),
            datetime(year, 3, 31, 23, 59, 59)
        )

    if "q2" in text:
        return (
            datetime(year, 4, 1),
            datetime(year, 6, 30, 23, 59, 59)
        )

    if "q3" in text:
        return (
            datetime(year, 7, 1),
            datetime(year, 9, 30, 23, 59, 59)
        )

    if "q4" in text:
        return (
            datetime(year, 10, 1),
            datetime(year, 12, 31, 23, 59, 59)
        )

    matches = re.findall(
        r"(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)",
        text
    )

    if not matches:
        return None, None

    start_month = MONTHS[matches[0]]
    end_month = MONTHS[matches[-1]]

    last_day = monthrange(year, end_month)[1]

    return (
        datetime(year, start_month, 1),
        datetime(year, end_month, last_day, 23, 59, 59)
    )


def parse_cdr_datetime(value):
    """
    Accepts multiple CDR timestamp formats.
    """

    if not value:
        return None

    value = value.strip()

    formats = [

        "%d/%m/%Y %H:%M",

        "%d/%m/%Y %H:%M:%S",

        "%Y-%m-%d %H:%M",

        "%Y-%m-%d %H:%M:%S"

    ]

    for fmt in formats:

        try:
            return datetime.strptime(value, fmt)
        except ValueError:
            pass

    return None