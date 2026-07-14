from fastapi import FastAPI, File, UploadFile, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from app.utils.resource_path import resource_path
from app.intelligence.enterprise_snapshot import EnterpriseSnapshot
from app.intelligence.strategic_analysis import StrategicAnalysis
from app.engines.ai_advisor import AIAdvisor
from datetime import datetime

from datetime import datetime
import csv
import io

from datetime import datetime, timedelta
import re

from app.adapters.yeastar_adapter import YeastarAdapter
from app.engines.eoe import EnterpriseObservationEngine
from app.engines.commercial_barometer import CommercialBarometer
from app.utils.date_utils import (
    get_coverage_months,
    get_period_window,
    parse_cdr_datetime
)

app = FastAPI(
    title="EIRA Detect",
    version="0.2"
)

templates = Jinja2Templates(
    directory=resource_path("app/templates")
)

adapter = YeastarAdapter()
engine = EnterpriseObservationEngine()

advisor = AIAdvisor()
strategic_engine = StrategicAnalysis()

LAST_SNAPSHOT = None


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={}
    )


@app.post("/upload")
async def upload(
    request: Request,
    client: str = Form(...),
    period: str = Form(...),
    revenue: float = Form(0),
    source: str = Form(...),
    file: UploadFile = File(...)
):

    # ----------------------------------------
    # Read uploaded CSV
    # ----------------------------------------

    contents = await file.read()
    text = contents.decode("utf-8")

    reader = csv.DictReader(io.StringIO(text))

    start_date, end_date = get_period_window(period)

    results = []

    interactions = 0

    severity_counts = {
        "LOW": 0,
        "MEDIUM": 0,
        "HIGH": 0,
        "CRITICAL": 0
    }

    observation_summary = {}
    friction_nodes = {}

    # ----------------------------------------
    # Analyse ONLY selected observation period
    # ----------------------------------------

    for row in reader:

        try:

            call_date = parse_cdr_datetime(row["Time"])

            if start_date and end_date:
                if not (start_date <= call_date <= end_date):
                    continue

        except Exception as e:
            print("DATE ERROR:", e)
            print(row)
            continue

        # Count ONLY records inside the observation window
        interactions += 1

        interaction = adapter.translate(row)

        observations = engine.analyse(interaction)

        node = interaction.destination or "Unknown"

        for obs in observations:

            sev = obs.severity.upper()

            if sev not in severity_counts:
                severity_counts[sev] = 0

            severity_counts[sev] += 1

            observation_summary[obs.code] = (
                observation_summary.get(obs.code, 0) + 1
            )

            friction_nodes[node] = (
                friction_nodes.get(node, 0) + 1
            )

            results.append({
                "code": obs.code,
                "severity": obs.severity,
                "risk": obs.commercial_risk
        })

            

    # ----------------------------------------
    # Commercial Barometer
    # ----------------------------------------

    observations = len(results)

    coverage_months = get_coverage_months(period)

    barometer = CommercialBarometer()

    metrics = barometer.compute(

        interactions=interactions,
        observations=observations,
        severity_counts=severity_counts,
        observation_summary=observation_summary,
        friction_nodes=friction_nodes,
        annual_revenue=revenue,
        coverage_months=coverage_months

    )

    health = metrics.enterprise_health

    # ----------------------------------------
    # Enterprise Snapshot
    # ----------------------------------------

    snapshot = EnterpriseSnapshot(

        client=client,
        period=period,
        source=source,

        interactions=interactions,
        observations=observations,

        enterprise_health=metrics.enterprise_health,

        ciq=metrics.ciq,
        cii=metrics.cii,
        civ=metrics.civ,
        cfi=metrics.cfi,
        ilr=metrics.ilr,

        annual_revenue=revenue,
        observed_revenue=metrics.observed_revenue,

        revenue_exposure=metrics.revenue_exposure,
        revenue_opportunity=metrics.revenue_opportunity,
        revenue_assurance=metrics.revenue_assurance,

        severity_counts=severity_counts,

        observation_summary=observation_summary,

        hotspots=[]
    )

    # ----------------------------------------
    # Executive Signal
    # ----------------------------------------

    if health >= 80:

        executive_signal = (
            f"Customer demand remains strong with "
            f"{metrics.ciq:.1f}% Customer Intent Quality. "
            f"Enterprise friction remains contained at "
            f"{metrics.cfi:.1f}%, exposing approximately "
            f"US${metrics.revenue_exposure:,.0f} during the observed period. "
            f"Management should prioritise the identified hotspot nodes to maximise customer throughput and revenue protection."
        )

    elif health >= 60:

        executive_signal = (
            f"Customer demand remains healthy; however enterprise friction has increased to "
            f"{metrics.cfi:.1f}% while Intent Leakage Risk stands at "
            f"{metrics.ilr:.1f}%. Approximately "
            f"US${metrics.revenue_exposure:,.0f} is commercially exposed during the observed period. "
            f"Immediate management attention should focus on the highest friction enterprise nodes."
        )

    else:

        executive_signal = (
            f"The enterprise is experiencing elevated commercial resistance. "
            f"Intent Leakage Risk has reached "
            f"{metrics.ilr:.1f}% with estimated revenue exposure of "
            f"US${metrics.revenue_exposure:,.0f}. "
            f"Customer journeys are failing to progress efficiently through critical operational nodes. "
            f"Executive intervention is recommended."
        )

    # ----------------------------------------
    # Executive summaries
    # ----------------------------------------

    top_observations = sorted(
        observation_summary.items(),
        key=lambda x: x[1],
        reverse=True
    )[:10]

    top_nodes = sorted(
        friction_nodes.items(),
        key=lambda x: x[1],
        reverse=True
    )[:10]

    # ----------------------------------------
    # Enterprise Hotspots
    # ----------------------------------------

    hotspots = []

    max_count = top_nodes[0][1] if top_nodes else 1

    for node, count in top_nodes:

        score = round((count / max_count) * 100)

        if score >= 80:
            colour = "🔴"
            status = "Critical"

        elif score >= 60:
            colour = "🟠"
            status = "High"

        elif score >= 40:
            colour = "🟡"
            status = "Moderate"

        else:
            colour = "🟢"
            status = "Low"

        hotspots.append({

            "node": node,
            "count": count,
            "score": score,
            "status": status,
            "colour": colour

        })

    # Update snapshot with calculated hotspots
    snapshot.hotspots = hotspots

    # ----------------------------------------
    # Render dashboard
    # ----------------------------------------

    global LAST_SNAPSHOT
    LAST_SNAPSHOT = snapshot

    return templates.TemplateResponse(

        request=request,

        name="results.html",

        context={

            "client": client,
            "period": period,
            "source": source,
            "generated": datetime.now().strftime("%d %B %Y %H:%M"),

            "annual_revenue": f"US${revenue:,.0f}",

            "observed_revenue": f"US${metrics.observed_revenue:,.0f}",

            "revenue_exposure": f"US${metrics.revenue_exposure:,.0f}",

            "revenue_opportunity": f"US${metrics.revenue_opportunity:,.0f}",

            "revenue_assurance": f"US${metrics.revenue_assurance:,.0f}",
            
            "recoverable": f"US${metrics.revenue_opportunity:,.0f}",

            "revenue_risk": f"US${metrics.revenue_exposure:,.0f}",

            "health": metrics.enterprise_health,

            "ciq": metrics.ciq,
            "cii": metrics.cii,
            "civ": metrics.civ,
            "cfi": metrics.cfi,
            "ilr": metrics.ilr,

            "ic": metrics.intent_confidence,

            "interactions": interactions,
            "observations": observations,

            "critical": severity_counts["CRITICAL"],
            "high": severity_counts["HIGH"],
            "medium": severity_counts["MEDIUM"],
            "low": severity_counts["LOW"],

            "executive_signal": executive_signal,

            "summary": top_observations,

            "nodes": top_nodes,

            "hotspots": hotspots,

            "results": results[:25]

        }

    )
@app.get("/strategic-analysis")
async def strategic_analysis(request: Request):

    global LAST_SNAPSHOT

    if LAST_SNAPSHOT is None:

        return templates.TemplateResponse(
            request=request,
            name="strategic.html",
            context={
                "error": "No enterprise analysis has been performed yet."
            }
        )

    # -----------------------------------
    # AI Advisor
    # -----------------------------------

    ai_insight = advisor.analyse(

        metrics=LAST_SNAPSHOT,

        observations=LAST_SNAPSHOT.observation_summary,

        hotspots=LAST_SNAPSHOT.hotspots

    )

    # -----------------------------------
    # Strategic Report
    # -----------------------------------

    report = strategic_engine.generate(

        snapshot=LAST_SNAPSHOT,

        ai=ai_insight

    )
    
    return templates.TemplateResponse(

        request=request,

        name="strategic.html",

        context={

            "snapshot": LAST_SNAPSHOT,

            "report": report

        }

    )

@app.get("/health")
def health():

    return {

        "status": "UP"

    }
