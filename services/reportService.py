from typing import List
from models.report import Report
from models.location import Location
from datetime import datetime
import uuid

__reports: List[Report] = []

async def get_reports() -> List[Report]:
    # async retrieve from DB
    return list(__reports)

async def add_report(description: str, location: Location) -> Report:
    now = datetime.now()
    report = Report(
        id=str(uuid.uuid4()),
        description=description,
        location=location,
        created_at=now
    )
    # async save to DB
    __reports.append(report)
    __reports.sort(key=lambda report: report.created_at, reverse=True)
    return report