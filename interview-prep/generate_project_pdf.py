#!/usr/bin/env python3
"""Generate DeployForge interview project PDF for Kranthi Jella."""

from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib.colors import HexColor, white, black
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    PageBreak, KeepTogether, ListFlowable, ListItem, HRFlowable
)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

OUTPUT = "/workspace/interview-prep/DeployForge_JPMC_Interview_Project.pdf"

NAVY = HexColor("#0B1F3A")
TEAL = HexColor("#0E7490")
SLATE = HexColor("#334155")
LIGHT = HexColor("#F1F5F9")
ACCENT = HexColor("#0369A1")
MUTED = HexColor("#64748B")
SOFT = HexColor("#E2E8F0")
GREEN = HexColor("#047857")
AMBER = HexColor("#B45309")


def styles():
    s = getSampleStyleSheet()
    s.add(ParagraphStyle(
        name="CoverTitle", fontName="Helvetica-Bold", fontSize=26,
        textColor=NAVY, alignment=TA_CENTER, spaceAfter=10, leading=32
    ))
    s.add(ParagraphStyle(
        name="CoverSub", fontName="Helvetica", fontSize=12,
        textColor=SLATE, alignment=TA_CENTER, spaceAfter=6, leading=16
    ))
    s.add(ParagraphStyle(
        name="Section", fontName="Helvetica-Bold", fontSize=14,
        textColor=NAVY, spaceBefore=16, spaceAfter=8, leading=18
    ))
    s.add(ParagraphStyle(
        name="SubSection", fontName="Helvetica-Bold", fontSize=11.5,
        textColor=TEAL, spaceBefore=12, spaceAfter=6, leading=15
    ))
    s.add(ParagraphStyle(
        name="Body", fontName="Helvetica", fontSize=9.5,
        textColor=SLATE, alignment=TA_JUSTIFY, spaceAfter=6, leading=13
    ))
    s.add(ParagraphStyle(
        name="BulletBody", fontName="Helvetica", fontSize=9.5,
        textColor=SLATE, leftIndent=12, spaceAfter=3, leading=12.5
    ))
    s.add(ParagraphStyle(
        name="Small", fontName="Helvetica", fontSize=8.5,
        textColor=MUTED, alignment=TA_CENTER, spaceAfter=4, leading=11
    ))
    s.add(ParagraphStyle(
        name="TableCell", fontName="Helvetica", fontSize=8,
        textColor=SLATE, leading=10.5
    ))
    s.add(ParagraphStyle(
        name="TableHead", fontName="Helvetica-Bold", fontSize=8,
        textColor=white, leading=10.5
    ))
    s.add(ParagraphStyle(
        name="Callout", fontName="Helvetica-Oblique", fontSize=9,
        textColor=NAVY, leftIndent=8, rightIndent=8, spaceBefore=4,
        spaceAfter=8, leading=12, backColor=LIGHT
    ))
    s.add(ParagraphStyle(
        name="CodeBlock", fontName="Courier", fontSize=8,
        textColor=SLATE, leading=10.5, leftIndent=6, spaceAfter=4
    ))
    s.add(ParagraphStyle(
        name="Footer", fontName="Helvetica", fontSize=8,
        textColor=MUTED, alignment=TA_CENTER
    ))
    return s


def bullet(text, style):
    return Paragraph(f"• {text}", style)


def header_footer(canvas, doc):
    canvas.saveState()
    canvas.setStrokeColor(SOFT)
    canvas.setLineWidth(0.5)
    canvas.line(0.7 * inch, letter[1] - 0.55 * inch, letter[0] - 0.7 * inch, letter[1] - 0.55 * inch)
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(MUTED)
    canvas.drawString(0.7 * inch, letter[1] - 0.45 * inch, "DeployForge | Interview Project Brief")
    canvas.drawRightString(letter[0] - 0.7 * inch, letter[1] - 0.45 * inch, "Confidential – Interview Prep")
    canvas.line(0.7 * inch, 0.55 * inch, letter[0] - 0.7 * inch, 0.55 * inch)
    canvas.drawCentredString(letter[0] / 2, 0.35 * inch, f"Page {doc.page}")
    canvas.restoreState()


def make_table(headers, rows, col_widths):
    st = styles()
    data = [[Paragraph(h, st["TableHead"]) for h in headers]]
    for row in rows:
        data.append([Paragraph(c, st["TableCell"]) for c in row])
    t = Table(data, colWidths=col_widths, repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("TEXTCOLOR", (0, 0), (-1, 0), white),
        ("BACKGROUND", (0, 1), (-1, -1), white),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [white, LIGHT]),
        ("GRID", (0, 0), (-1, -1), 0.4, SOFT),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ]))
    return t


def build():
    st = styles()
    doc = SimpleDocTemplate(
        OUTPUT, pagesize=letter,
        leftMargin=0.7 * inch, rightMargin=0.7 * inch,
        topMargin=0.75 * inch, bottomMargin=0.75 * inch
    )
    story = []

    # ===== COVER =====
    story.append(Spacer(1, 1.2 * inch))
    story.append(Paragraph("DeployForge", st["CoverTitle"]))
    story.append(Paragraph(
        "Managed Application Deployment &amp; Fleet Control Platform",
        st["CoverSub"]
    ))
    story.append(Spacer(1, 0.15 * inch))
    story.append(HRFlowable(width="60%", thickness=1.2, color=TEAL, spaceBefore=4, spaceAfter=12, hAlign="CENTER"))
    story.append(Paragraph(
        "A realistic interview project modeled on Amazon SDE II – Managed Applications Platform (MAP)<br/>"
        "and grounded in JPMorgan Chase Software Engineer experience",
        st["CoverSub"]
    ))
    story.append(Spacer(1, 0.35 * inch))
    cover_meta = [
        ["Candidate", "Kranthi Jella"],
        ["Target Role", "Software Dev Engineer II, Managed Applications Platform (Amazon)"],
        ["Source Experience", "Software Engineer, JPMorgan Chase &amp; Co. (Jun 2024 – Present)"],
        ["Document Type", "Detailed Project Brief for Interview Preparation"],
        ["Focus Areas", "Continuous Deployment • Fleet Scaling • Idempotency • Observability • Security"],
    ]
    meta_data = [[Paragraph(f"<b>{k}</b>", st["TableCell"]), Paragraph(v, st["TableCell"])] for k, v in cover_meta]
    meta_t = Table(meta_data, colWidths=[1.6 * inch, 5.0 * inch])
    meta_t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (0, -1), LIGHT),
        ("BOX", (0, 0), (-1, -1), 0.8, TEAL),
        ("INNERGRID", (0, 0), (-1, -1), 0.3, SOFT),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
    ]))
    story.append(meta_t)
    story.append(Spacer(1, 0.5 * inch))
    story.append(Paragraph(
        "Purpose: Use this document to explain a production-grade system design in depth during "
        "Amazon SDE II interviews (system design, behavioral/LP, coding depth). Every major feature "
        "maps to a real JPMorgan bullet and to Amazon MAP job language.",
        st["Body"]
    ))
    story.append(PageBreak())

    # ===== 1. WHY THIS PROJECT =====
    story.append(Paragraph("1. Why This Project (Job Description Match)", st["Section"]))
    story.append(Paragraph(
        "Your resume file targets <b>Amazon SDE II – Managed Applications Platform (MAP)</b> "
        "(Job ID examples: 10414306). MAP owns software that powers fully automated deployments, "
        "OS upgrades/patching, and dynamic fleet scaling so Amazon engineers can change running "
        "applications without outages. They also emphasize containers, serverless infrastructure, "
        "and platform services used daily by tens of thousands of engineers.",
        st["Body"]
    ))
    story.append(Paragraph(
        "Your JPMorgan experience is a near-perfect narrative bridge: Spring Boot + Kafka transactional "
        "platforms, Kubernetes/Terraform containerization, Jenkins CI/CD hardening, OAuth/Vault/mTLS "
        "security, Datadog/Grafana observability, and multi-team REST contracts. DeployForge packages "
        "those skills into one coherent “managed apps platform” story interviewers can map directly to MAP.",
        st["Body"]
    ))

    story.append(Paragraph("1.1 Closest Matching Job Description", st["SubSection"]))
    story.append(Paragraph("<b>Primary match: Amazon – Software Dev Engineer II, Managed Applications Platform</b>", st["BulletBody"]))
    for line in [
        "Build systems for automated continuous deployment and zero-downtime change",
        "Dynamic fleet scaling and host/runtime management at large scale",
        "Provide containers and serverless infrastructure platforms (not only consume them)",
        "Design large-scale multi-tiered, multi-threaded, distributed software (Java/C#/C++/Perl)",
        "Owning reliability, scaling, design patterns, and full SDLC/ops excellence",
    ]:
        story.append(bullet(line, st["BulletBody"]))

    story.append(Paragraph("Strong secondary matches (same skill signature):", st["Body"]))
    for line in [
        "JPMorgan Chase – Lead/Software Engineer (Java, Spring Boot, Kafka, Microservices)",
        "Amazon SDE II roles emphasizing distributed systems, fleet management, reliability, CI/CD",
        "Platform/infra engineering roles around deployment orchestration and safe rollouts",
    ]:
        story.append(bullet(line, st["BulletBody"]))

    story.append(Paragraph("1.2 Resume ↔ JD ↔ Project Capability Matrix", st["SubSection"]))
    matrix = make_table(
        ["JPMorgan Resume Bullet", "Amazon MAP JD Theme", "DeployForge Feature"],
        [
            [
                "Spring Boot + AWS Lambda for high-volume transactional workloads",
                "Large-scale distributed multi-tier services",
                "Control-plane APIs + async worker tier on Spring Boot; Lambda-style deploy hooks",
            ],
            [
                "Kafka patterns reducing duplicate transactions by 90%",
                "Reliability &amp; safe automated change",
                "Idempotent deployment commands with Kafka + outbox + dedupe store",
            ],
            [
                "Jenkins CI/CD; test coverage 65%→88%; bug escape −45%",
                "Fully automated continuous deployment workflow",
                "Pipeline-as-code gates, progressive delivery, automated rollback",
            ],
            [
                "K8s + Terraform; deploy time −80%; compute cost −25%",
                "Containers, serverless infra, fleet management",
                "Fleet inventory, desired-state reconciler, Terraform modules + K8s deploy adapters",
            ],
            [
                "OAuth 2.0, Vault, mTLS for compliance",
                "Production platform safety for tens of thousands of engineers",
                "Service authN/Z, secrets injection, mTLS between control plane and agents",
            ],
            [
                "Datadog + Grafana; incident detection −50%",
                "Operational excellence / livesite ownership",
                "Deploy traces, SLO dashboards, alertable rollout metrics",
            ],
            [
                "REST APIs with 8 downstream teams",
                "Platform products used by every engineer",
                "Versioned public APIs + SDKs; typed service contracts",
            ],
            [
                "GenAI triage assistant (OpenAI + LangChain); triage +30%",
                "Reduce builder toil; operational leverage",
                "Ops Copilot: NL retrieval over runbooks + deploy failure RCA hints",
            ],
        ],
        [2.35 * inch, 2.0 * inch, 2.55 * inch],
    )
    story.append(matrix)
    story.append(PageBreak())

    # ===== 2. PROBLEM STATEMENT =====
    story.append(Paragraph("2. Problem Statement &amp; Product Goals", st["Section"]))
    story.append(Paragraph(
        "<b>Problem:</b> Application teams struggle to ship safely at scale. Manual deploys cause "
        "outages, duplicate deploy commands create inconsistent fleets, patches race with traffic "
        "shifts, and operators lack a single control plane for “desired vs actual” host state. "
        "Compliance environments amplify the risk: secrets leak, rollbacks are slow, and incident "
        "triage is tribal knowledge.",
        st["Body"]
    ))
    story.append(Paragraph(
        "<b>Solution – DeployForge:</b> An internal Managed Application Platform that accepts a "
        "desired state (artifact version, replica count, region, safety policy), orchestrates "
        "event-driven rollouts, keeps fleets reconciled, enforces security gates, and exposes "
        "observability + an AI-assisted ops assistant.",
        st["Body"]
    ))

    story.append(Paragraph("2.1 Product Goals (measurable)", st["SubSection"]))
    goals = make_table(
        ["Goal", "Target Metric", "Interview Angle"],
        [
            ["Zero-downtime rollouts", "Canary → 100% with auto-rollback on SLO breach", "Reliability &amp; progressive delivery design"],
            ["Exactly-once deploy intent", "≥90% reduction in duplicate/conflicting apply actions", "Kafka idempotency / outbox pattern"],
            ["Faster, safer CI→prod path", "Deploy lead time −80% vs manual; coverage gates enforced", "CI/CD and quality bars"],
            ["Cheaper, right-sized fleets", "Idle compute cost −20–25% via policy-based scaling", "Fleet management economics"],
            ["Faster incident detection &amp; triage", "MTTD −50%; triage time −30% with Ops Copilot", "Observability + GenAI productivity"],
        ],
        [1.8 * inch, 2.6 * inch, 2.5 * inch],
    )
    story.append(goals)

    story.append(Paragraph("2.2 Non-Goals (say this in interview to show judgment)", st["SubSection"]))
    for line in [
        "Not a full PaaS replacing Kubernetes; it orchestrates and governs deploys on top of K8s/EC2/Lambda adapters",
        "Not a generic CI build system; it consumes build artifacts and focuses on release + fleet runtime",
        "Not multi-tenant SaaS for external customers in v1; designed as an internal enterprise platform",
    ]:
        story.append(bullet(line, st["BulletBody"]))

    # ===== 3. ARCHITECTURE =====
    story.append(Paragraph("3. System Architecture", st["Section"]))
    story.append(Paragraph(
        "DeployForge is a multi-tiered distributed system: a synchronous control plane (REST APIs), "
        "an asynchronous orchestration plane (Kafka), a fleet agent/reconciler plane, and shared "
        "data/observability/security foundations.",
        st["Body"]
    ))

    story.append(Paragraph("3.1 Logical Components", st["SubSection"]))
    comps = make_table(
        ["Component", "Responsibility", "Tech"],
        [
            ["API Gateway / Edge", "Auth, rate limits, routing to control-plane services", "ALB / API GW + Spring Security"],
            ["Deploy Service", "Create/cancel deployments; validate policies; emit commands", "Java Spring Boot"],
            ["Fleet Service", "Desired capacity, host inventory, scaling policies", "Java Spring Boot"],
            ["Orchestrator Workers", "Consume deploy events; drive canary/batch steps; rollback", "Spring Kafka consumers"],
            ["Reconciler", "Converge actual → desired (K8s/EC2/Lambda adapters)", "Workers + controllers"],
            ["Idempotency Store", "Dedupe keys for commands &amp; transactions", "PostgreSQL / Redis"],
            ["Secrets Plane", "Inject short-lived secrets into deploy steps", "HashiCorp Vault"],
            ["Observability", "Traces, metrics, logs, SLO burn alerts", "OpenTelemetry → Datadog/Grafana"],
            ["Ops Copilot", "NL retrieval over runbooks + failed-deploy context", "OpenAI API + LangChain"],
        ],
        [1.55 * inch, 3.3 * inch, 2.05 * inch],
    )
    story.append(comps)

    story.append(Paragraph("3.2 High-Level Flow (happy path)", st["SubSection"]))
    for i, line in enumerate([
        "Engineer or CI pipeline calls POST /v1/deployments with artifact, fleet, and safety policy (canary %, bake time, rollback SLO).",
        "Deploy Service validates RBAC, artifact signature, and environment freeze windows; writes a Deployment record.",
        "An outbox event DeploymentRequested is published to Kafka (transactionally with the DB write).",
        "Orchestrator assigns a rollout plan (canary wave → stepwise batches → full).",
        "Each wave emits IdempotentApplyCommand events; Fleet agents/adapters apply once using idempotency keys.",
        "Health evaluators watch error rate/latency/saturation; on breach → RollbackRequested; on success → next wave.",
        "Fleet reconciler continuously audits desired vs actual replicas and patch versions.",
        "Dashboards + Ops Copilot surface status and suggest RCA for failures.",
    ], 1):
        story.append(Paragraph(f"{i}. {line}", st["BulletBody"]))

    story.append(Paragraph("3.3 Architecture Sketch (text form for whiteboard)", st["SubSection"]))
    story.append(Paragraph(
        "[CI/Jenkins] → [Artifact Registry] → [DeployForge API]<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"
        "↓ SQL + Outbox<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"
        "[Kafka: deploy.commands | deploy.events | fleet.telemetry]<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"
        "↓&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;↓<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"
        "[Orchestrator Workers]&nbsp;&nbsp;&nbsp;[Fleet Reconciler]<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"
        "↓ adapters&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;↓<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"
        "[K8s | EC2 ASG | Lambda]&nbsp;&nbsp;[Hosts / Pods / Functions]<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"
        "↘&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;/ <br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"
        "[OTel → Datadog/Grafana] + [Ops Copilot]",
        st["CodeBlock"]
    ))
    story.append(PageBreak())

    # ===== 4. DOMAIN MODEL =====
    story.append(Paragraph("4. Domain Model &amp; Design Patterns", st["Section"]))
    story.append(Paragraph(
        "Interviewers expect OOD and design patterns for reliability/scaling. DeployForge uses a "
        "clear domain model with patterns you already cite on your resume.",
        st["Body"]
    ))

    story.append(Paragraph("4.1 Core Entities", st["SubSection"]))
    ents = make_table(
        ["Entity", "Key Fields", "Notes"],
        [
            ["Application", "appId, owners, riskTier, envs", "Logical service registered on the platform"],
            ["Fleet", "fleetId, computeType, desiredCount, regions", "Unit of capacity under management"],
            ["Artifact", "version, digest, signedBy, sbomRef", "Immutable release candidate"],
            ["Deployment", "deployId, strategy, status, policy", "State machine: REQUESTED→CANARY→ROLLING→DONE/FAILED/ROLLED_BACK"],
            ["RolloutWave", "waveId, percent, bakeSeconds", "Progressive delivery steps"],
            ["ApplyCommand", "commandId, idempotencyKey, target", "Must be safe under at-least-once Kafka delivery"],
            ["HostInstance", "instanceId, version, health, lastSeen", "Actual state for reconciliation"],
            ["ScalePolicy", "min, max, metrics, cooldown", "Dynamic fleet scaling rules"],
        ],
        [1.4 * inch, 2.6 * inch, 2.9 * inch],
    )
    story.append(ents)

    story.append(Paragraph("4.2 Design Patterns to Defend in Interview", st["SubSection"]))
    pats = make_table(
        ["Pattern", "Where Used", "Why"],
        [
            ["Transactional Outbox", "Deploy Service DB write + Kafka publish", "Avoids dual-write inconsistency"],
            ["Idempotent Consumer", "Orchestrator &amp; adapters", "Handles Kafka retries without double apply"],
            ["Saga / Process Manager", "Multi-wave rollout + rollback", "Long-running distributed workflow"],
            ["Strategy", "Canary vs blue/green vs rolling", "Pluggable rollout policies"],
            ["Adapter / Port", "K8s, EC2, Lambda deploy backends", "Platform extensibility without rewrite"],
            ["Circuit Breaker + Bulkhead", "Calls to registries and cloud APIs", "Contain blast radius under cloud faults"],
            ["Desired-State Reconciliation", "Fleet reconciler loop", "Self-healing fleets (controller pattern)"],
            ["API Gateway + BFF-ish contracts", "External vs internal APIs", "Stable contracts for many consumer teams"],
        ],
        [1.7 * inch, 2.3 * inch, 2.9 * inch],
    )
    story.append(pats)

    # ===== 5. KEY FEATURE DEPTH =====
    story.append(Paragraph("5. Deep Dive Features (Talk These First)", st["Section"]))

    story.append(Paragraph("5.1 Idempotent Deployment Commands (maps to “90% fewer duplicates”)", st["SubSection"]))
    story.append(Paragraph(
        "Kafka provides at-least-once delivery. Duplicate messages must not apply a deploy twice "
        "(dangerous for stateful migrations and capacity thrash). DeployForge generates an "
        "<b>idempotency key</b> = hash(deploymentId, waveId, targetId, artifactDigest). Workers "
        "insert the key into a unique constraint store before side effects. On conflict, they short-circuit "
        "as a no-op success. Combined with transactional outbox, this turned chaotic redelivery into "
        "deterministic apply behavior—your JPMC “duplicate transactions −90%” story becomes a precise "
        "platform explanation rather than a vague claim.",
        st["Body"]
    ))
    story.append(Paragraph(
        "Edge cases to mention: poisoned messages → DLQ after N retries; clock skew on key TTL; "
        "partial failure after side effect but before key commit (solve with “prepare token” or "
        "adapter-level compare-and-set on desired version).",
        st["Body"]
    ))

    story.append(Paragraph("5.2 Progressive Delivery &amp; Auto-Rollback", st["SubSection"]))
    story.append(Paragraph(
        "Default strategy: 5% canary → bake → 25% → 50% → 100%. Each wave checks composite health: "
        "5xx rate, p99 latency, saturation, and business golden signals. Breach of policy triggers "
        "compensating rollback saga to last-known-good artifact. This is how you narrate Amazon MAP’s "
        "“change running apps without outage” promise.",
        st["Body"]
    ))

    story.append(Paragraph("5.3 Fleet Scaling &amp; Desired-State Control", st["SubSection"]))
    story.append(Paragraph(
        "Fleet Service stores desiredCount and ScalePolicy. Reconciler compares inventory telemetry "
        "to desired state every N seconds and emits scale-out/in commands. Patch orchestration can "
        "drain instances in batches (similar spirit to host patching platforms). Cost savings narrative "
        "ties to avoiding over-provisioned always-on replicas and standardizing compute shapes via Terraform modules.",
        st["Body"]
    ))

    story.append(Paragraph("5.4 Security Hardening for Compliance Environments", st["SubSection"]))
    story.append(Paragraph(
        "OAuth 2.0 / OIDC for human and service identities; least-privilege RBAC (deploy:prod requires "
        "elevated role + change ticket). HashiCorp Vault dynamic secrets injected only into running "
        "deploy steps. mTLS between control plane and agents. Artifact signature verification before apply. "
        "This maps your JPMC compliance work and Amazon’s expectation that platform mistakes affect "
        "tens of thousands of engineers.",
        st["Body"]
    ))

    story.append(Paragraph("5.5 Observability &amp; Ops Copilot", st["SubSection"]))
    story.append(Paragraph(
        "Every deployment carries a traceId through Kafka headers and adapter calls. Metrics: rollout "
        "success rate, wave duration, rollback rate, reconcile lag. Logs structured with deployId. "
        "Ops Copilot embeds runbooks + recent incident notes; engineers ask “why did payment-api canary fail?” "
        "and get retrieved evidence + likely causes—matching your GenAI triage acceleration bullet.",
        st["Body"]
    ))
    story.append(PageBreak())

    # ===== 6. APIs =====
    story.append(Paragraph("6. API Design (REST Contracts)", st["Section"]))
    story.append(Paragraph(
        "Stable contracts matter when many teams integrate (your “8 downstream teams” experience). "
        "Version APIs, use problem+json errors, and keep commands explicit.",
        st["Body"]
    ))
    apis = make_table(
        ["Method &amp; Path", "Purpose", "Key Request / Response"],
        [
            ["POST /v1/apps/{appId}/deployments", "Start deployment", "artifactVersion, strategy, fleetId, policy → deployId"],
            ["GET /v1/deployments/{deployId}", "Status + wave progress", "status, waves[], healthSnapshot"],
            ["POST /v1/deployments/{deployId}:cancel", "Stop rollout", "reason → CANCELING"],
            ["POST /v1/deployments/{deployId}:rollback", "Force rollback", "toVersion optional"],
            ["PUT /v1/fleets/{fleetId}/desired-state", "Set capacity/version", "desiredCount, artifactVersion"],
            ["GET /v1/fleets/{fleetId}/inventory", "Actual hosts/pods", "instances[], driftCount"],
            ["POST /v1/fleets/{fleetId}/scale-policies", "Attach autoscaling", "min/max/metric/threshold"],
            ["GET /v1/ops/copilot/query", "NL ops assist", "question, deployId context → answer + citations"],
        ],
        [2.4 * inch, 1.8 * inch, 2.7 * inch],
    )
    story.append(apis)

    story.append(Paragraph("Example request body:", st["SubSection"]))
    story.append(Paragraph(
        '{ "artifactVersion": "payments-2.14.3", "fleetId": "payments-prod-west", '
        '"strategy": "CANARY", "policy": { "canaryPercent": 5, "bakeSeconds": 300, '
        '"rollbackOn": ["error_rate&gt;1%", "p99_ms&gt;400"] }, '
        '"idempotencyKey": "ci-job-88421" }',
        st["CodeBlock"]
    ))

    # ===== 7. DATA / EVENTS =====
    story.append(Paragraph("7. Data &amp; Event Design", st["Section"]))
    story.append(Paragraph("7.1 Storage", st["SubSection"]))
    for line in [
        "PostgreSQL: deployments, fleets, outbox, idempotency_keys (unique), audit_log",
        "Redis (optional): hot idempotency cache + rate limiting + leader election for reconciler shards",
        "Object store: rollout artifacts metadata/SBOM pointers (not the binary itself if registry exists)",
    ]:
        story.append(bullet(line, st["BulletBody"]))

    story.append(Paragraph("7.2 Kafka Topics", st["SubSection"]))
    topics = make_table(
        ["Topic", "Producers", "Consumers", "Semantics"],
        [
            ["deploy.commands", "Deploy API / Orchestrator", "Adapters, workers", "Keyed by fleetId for ordering"],
            ["deploy.events", "Workers / adapters", "Orchestrator, projections", "Status transitions"],
            ["fleet.telemetry", "Agents", "Reconciler, metrics", "High volume; compact where possible"],
            ["deploy.dlq", "Workers", "Ops tooling", "Poison message quarantine"],
        ],
        [1.5 * inch, 1.7 * inch, 1.7 * inch, 2.0 * inch],
    )
    story.append(topics)

    # ===== 8. CI/CD TECH =====
    story.append(Paragraph("8. Tech Stack &amp; Delivery", st["Section"]))
    stack = make_table(
        ["Layer", "Choices", "Resume Tie-in"],
        [
            ["Languages", "Java 17+/21, Python (pipelines/copilot helpers), Bash/TypeScript for tooling", "Java primary; multi-language fluency"],
            ["Frameworks", "Spring Boot, Spring Security, Spring Kafka", "Core JPMC stack"],
            ["Messaging", "Apache Kafka", "Duplicate reduction / event-driven workflows"],
            ["Compute", "Kubernetes + AWS Lambda adapters; optional EC2 ASG", "Containerization + serverless"],
            ["IaC", "Terraform modules for control plane &amp; fleets", "Terraform cost/deploy wins"],
            ["CI/CD", "Jenkins pipelines with quality gates &amp; progressive deploy jobs", "Coverage 65→88% story"],
            ["Security", "OAuth2/OIDC, Vault, mTLS", "Compliance hardening"],
            ["Observability", "OpenTelemetry, Datadog, Grafana", "MTTD reduction"],
            ["AI Assist", "OpenAI API + LangChain retrieval over ops docs", "Incident triage acceleration"],
        ],
        [1.3 * inch, 3.1 * inch, 2.5 * inch],
    )
    story.append(stack)
    story.append(PageBreak())

    # ===== 9. SCALE / RELIABILITY =====
    story.append(Paragraph("9. Scalability, Reliability &amp; Failure Modes", st["Section"]))
    story.append(Paragraph(
        "Amazon MAP language stresses millions of servers and tens of thousands of applications. "
        "You do not claim literal Amazon scale; you show you understand the control-plane scaling model.",
        st["Body"]
    ))
    story.append(Paragraph("9.1 Scaling Approach", st["SubSection"]))
    for line in [
        "Shard orchestrator/reconciler work by fleetId hash; Kafka partitions aligned to shard keys",
        "Separate read models for status dashboards to protect write path",
        "Back-pressure: limit concurrent applies per fleet and per environment",
        "Stateless API pods horizontal scale; sticky concerns only in DB/Kafka",
        "Telemetry sampled/aggregated to avoid drowning the control plane",
    ]:
        story.append(bullet(line, st["BulletBody"]))

    story.append(Paragraph("9.2 Failure Modes &amp; Mitigations", st["SubSection"]))
    fails = make_table(
        ["Failure", "Impact", "Mitigation"],
        [
            ["Duplicate Kafka delivery", "Double deploy / thrashing", "Idempotency keys + CAS on desired version"],
            ["Orchestrator crash mid-wave", "Stuck deployment", "State machine persisted; another worker resumes"],
            ["Bad artifact passes CI", "Customer-facing errors", "Canary + auto-rollback + signed artifacts"],
            ["Cloud API rate limit", "Deploy stalls", "Exponential backoff, jitter, bulkheads"],
            ["Partial region outage", "Uneven fleet", "Region-aware waves; degraded mode holds new deploys"],
            ["Secret leak risk", "Compliance incident", "Vault short TTLs; no secrets in Kafka payloads"],
            ["Split-brain desired state", "Oscillating reconcile", "Single writer per fleet via partition ownership"],
        ],
        [1.9 * inch, 1.9 * inch, 3.1 * inch],
    )
    story.append(fails)

    story.append(Paragraph("9.3 SLOs (example)", st["SubSection"]))
    for line in [
        "Deploy API availability 99.9%",
        "Successful rollout completion (no rollback) ≥ 98% for standard services",
        "Reconcile lag p95 &lt; 60s for fleets under policy limits",
        "Time-to-rollback p95 &lt; 5 minutes after SLO breach detection",
    ]:
        story.append(bullet(line, st["BulletBody"]))

    # ===== 10. SECURITY =====
    story.append(Paragraph("10. Security &amp; Compliance Model", st["Section"]))
    for line in [
        "Authentication: OIDC tokens for humans; mTLS client certs + OAuth client credentials for agents/services",
        "Authorization: RBAC with environment-scoped permissions; break-glass audited elevates",
        "Change control: production deploys require linked change ID for high-risk tiers",
        "Secrets: Vault dynamic DB/cloud credentials; injection at apply time only",
        "Supply chain: artifact digest pin + signature verify; SBOM retained for audit",
        "Data protection: PII minimized in logs; encrypt at rest for DB; TLS everywhere",
        "Audit: immutable append-only audit_log for who requested what deploy/scale action",
    ]:
        story.append(bullet(line, st["BulletBody"]))

    # ===== 11. TESTING =====
    story.append(Paragraph("11. Testing &amp; Quality Strategy", st["Section"]))
    story.append(Paragraph(
        "Your resume quantifies coverage and bug-escape improvements. In interview, connect that to "
        "a concrete pyramid for DeployForge:",
        st["Body"]
    ))
    for line in [
        "Unit: state machine transitions, idempotency key generation, policy evaluation (JUnit/Mockito)",
        "Component: Spring Boot tests with Testcontainers (Postgres + Kafka)",
        "Contract: OpenAPI contract tests for downstream consumers",
        "Integration: adapter dry-runs against a kube kind/minikube or mocked AWS APIs",
        "Resilience: chaos tests for duplicate events, worker kills mid-wave, delayed telemetry",
        "Pipeline gates: coverage threshold (e.g., 85%+ on critical packages), vuln scan, signed build",
    ]:
        story.append(bullet(line, st["BulletBody"]))

    story.append(PageBreak())

    # ===== 12. ROADMAP =====
    story.append(Paragraph("12. Delivery Plan (how you “led” the project)", st["Section"]))
    plan = make_table(
        ["Phase", "Scope", "Outcome"],
        [
            ["0 – Foundations", "Domain model, Deploy API, Postgres, auth skeleton", "Single-env rolling deploy for 1 pilot app"],
            ["1 – Safe Rollouts", "Kafka outbox, canary waves, health gates, rollback", "Duplicate applies eliminated; auto-rollback live"],
            ["2 – Fleet Control", "Inventory + reconciler + scale policies + Terraform modules", "Deploy time and compute cost drops on pilot fleets"],
            ["3 – Hardening", "Vault/mTLS, audit, multi-env promotion, DLQ tooling", "Compliance sign-off; multi-team onboarding"],
            ["4 – Leverage", "Unified dashboards + Ops Copilot", "Faster triage; platform self-serve adoption"],
        ],
        [1.4 * inch, 3.2 * inch, 2.3 * inch],
    )
    story.append(plan)

    # ===== 13. INTERVIEW STAR =====
    story.append(Paragraph("13. STAR Stories Derived From This Project", st["Section"]))
    story.append(Paragraph(
        "Use DeployForge as the “glue narrative,” but keep metrics honest to your resume. "
        "Structure: Situation → Task → Action → Result, then map to Amazon Leadership Principles.",
        st["Body"]
    ))

    story.append(Paragraph("13.1 Ownership / Deliver Results – Idempotent transactional deploys", st["SubSection"]))
    story.append(Paragraph(
        "<b>S:</b> High-volume workflows saw duplicate side effects under retries on a Kafka-based platform.<br/>"
        "<b>T:</b> Make apply/deploy intents safe under at-least-once delivery without slowing release cadence.<br/>"
        "<b>A:</b> Introduced transactional outbox + unique idempotency keys + consumer short-circuit; redesign apply path to CAS desired version.<br/>"
        "<b>R:</b> Duplicate transactions/applies reduced by ~90%; released confidently under load.<br/>"
        "<b>LPs:</b> Ownership, Dive Deep, Insist on the Highest Standards.",
        st["Body"]
    ))

    story.append(Paragraph("13.2 Invent &amp; Simplify – Containerization + Terraform", st["SubSection"]))
    story.append(Paragraph(
        "<b>S:</b> Legacy modules deployed inconsistently; long lead times and environment drift.<br/>"
        "<b>T:</b> Standardize packaging and infrastructure for mission-critical services.<br/>"
        "<b>A:</b> Led containerization on Kubernetes; Terraform modules for repeatable fleets; integrated into Jenkins CD.<br/>"
        "<b>R:</b> Deployment times cut ~80%; compute costs down ~25%.<br/>"
        "<b>LPs:</b> Invent and Simplify, Frugality, Bias for Action.",
        st["Body"]
    ))

    story.append(Paragraph("13.3 Highest Standards – Test/CD quality bar", st["SubSection"]))
    story.append(Paragraph(
        "<b>S:</b> Bug escapes and fear of releases in a compliance-sensitive environment.<br/>"
        "<b>T:</b> Raise automated confidence so CD is safe.<br/>"
        "<b>A:</b> Expanded JUnit/integration suites, coverage gates in Jenkins, contract checks for multi-team APIs.<br/>"
        "<b>R:</b> Coverage 65%→88%; bug escape rate −45%.<br/>"
        "<b>LPs:</b> Insist on the Highest Standards, Earn Trust.",
        st["Body"]
    ))

    story.append(Paragraph("13.4 Dive Deep / Are Right, A Lot – Observability", st["SubSection"]))
    story.append(Paragraph(
        "<b>S:</b> Slow incident detection in multi-tier microservices.<br/>"
        "<b>T:</b> Reduce MTTD for deploy-related and runtime faults.<br/>"
        "<b>A:</b> Distributed tracing + RED/USE dashboards; deploy-correlated alerts.<br/>"
        "<b>R:</b> Incident detection time reduced &gt;50%.<br/>"
        "<b>LPs:</b> Dive Deep, Customer Obsession (internal engineer customers).",
        st["Body"]
    ))

    story.append(Paragraph("13.5 Learn &amp; Be Curious – Ops Copilot", st["SubSection"]))
    story.append(Paragraph(
        "<b>S:</b> Triage depended on scattered runbooks during incidents.<br/>"
        "<b>T:</b> Accelerate retrieval of operational knowledge.<br/>"
        "<b>A:</b> Prototyped GenAI assistant with OpenAI + LangChain over docs and incident context.<br/>"
        "<b>R:</b> Incident triage accelerated ~30%.<br/>"
        "<b>LPs:</b> Learn and Be Curious, Deliver Results.",
        st["Body"]
    ))

    # ===== 14. SYSTEM DESIGN PROMPTS =====
    story.append(Paragraph("14. Practice System Design Prompts (MAP-flavored)", st["Section"]))
    for line in [
        "Design a continuous deployment control plane that can roll out to thousands of microservices safely.",
        "How would you implement exactly-once deploy intent on top of Kafka?",
        "Design a fleet reconciler that manages desired vs actual capacity across regions.",
        "How do you auto-rollback a canary when metrics are delayed or noisy?",
        "Design secret distribution for deploy agents without putting secrets on the event bus.",
        "How would you shard and operate this control plane for 10k applications?",
    ]:
        story.append(bullet(line, st["BulletBody"]))
    story.append(PageBreak())

    # ===== 15. WHITEBOARD TALK TRACK =====
    story.append(Paragraph("15. 10-Minute Whiteboard Talk Track", st["Section"]))
    story.append(Paragraph(
        "Use this exact sequence when an interviewer says “Tell me about a distributed system you built.”",
        st["Body"]
    ))
    for i, line in enumerate([
        "Frame: “I built DeployForge-style managed deploy + fleet control for high-volume services—closest analog to Amazon MAP.”",
        "Customers: internal engineering teams needing safe CD, patching/rollouts, and scale without outages.",
        "Requirements: exactly-once intent, progressive delivery, reconcile loop, security/compliance, observability.",
        "Draw boxes: API, Orchestrator, Kafka, DB/Outbox, Adapters (K8s/Lambda), Telemetry, Copilot.",
        "Deep dive one hard problem: idempotency under retries (your strongest quantified story).",
        "Deep dive second: canary + auto-rollback health evaluation.",
        "Scale story: partition by fleetId, back-pressure, separate read models.",
        "Ops story: tracing, SLOs, MTTD improvement; mention GenAI triage as leverage.",
        "Tradeoffs: at-least-once + idempotency vs trying true XA; progressive delivery complexity vs blast radius.",
        "Close with impact metrics from resume and what you’d build next (multi-region active/active control plane).",
    ], 1):
        story.append(Paragraph(f"{i}. {line}", st["BulletBody"]))

    # ===== 16. TRADEOFFS =====
    story.append(Paragraph("16. Key Tradeoffs (sound senior)", st["Section"]))
    trades = make_table(
        ["Decision", "Chosen", "Alternative", "Why Chosen"],
        [
            ["Delivery semantics", "At-least-once + idempotency", "Exactly-once broker features only", "End-to-end safety must include consumers/adapters"],
            ["Rollout default", "Canary progressive", "Immediate all-at-once", "Protects availability for multi-tenant platform users"],
            ["State ownership", "Control plane desired state", "Push-only imperative scripts", "Enables reconcile/self-heal and auditability"],
            ["Compute adapters", "Pluggable ports", "K8s-only", "Matches hybrid enterprise reality (K8s + Lambda)"],
            ["Secrets transport", "Vault at apply time", "Encrypt secrets in Kafka", "Reduces secret sprawl and message leakage risk"],
        ],
        [1.5 * inch, 1.6 * inch, 1.7 * inch, 2.1 * inch],
    )
    story.append(trades)

    # ===== 17. METRICS CHEAT =====
    story.append(Paragraph("17. Metrics Cheat Sheet (memorize)", st["Section"]))
    metrics = make_table(
        ["Metric", "Number", "Use When"],
        [
            ["Duplicate transactions/applies reduced", "90%", "Kafka reliability / idempotency deep dive"],
            ["Automated test coverage", "65% → 88%", "CI/CD and quality bar"],
            ["Bug escape rate", "−45%", "Highest Standards / operational excellence"],
            ["Deployment time", "−80%", "Containerization / CD platform value"],
            ["Compute cost", "−25%", "Fleet efficiency / Frugality"],
            ["Incident detection time", "−50%+", "Observability Dive Deep"],
            ["Incident triage speed", "+30%", "GenAI Ops Copilot"],
            ["Downstream API consumers", "8 teams", "Contract design &amp; collaboration"],
        ],
        [2.4 * inch, 1.3 * inch, 3.2 * inch],
    )
    story.append(metrics)

    # ===== 18. FAQ =====
    story.append(Paragraph("18. Likely Interview Questions &amp; Model Answers (short)", st["Section"]))
    story.append(Paragraph("<b>Q: How is this different from Jenkins/Argo?</b>", st["BulletBody"]))
    story.append(Paragraph(
        "A: Jenkins builds/promotes artifacts. DeployForge owns desired runtime state, progressive waves, "
        "fleet reconciliation, and policy-driven safety across compute adapters—closer to a managed apps control plane.",
        st["Body"]
    ))
    story.append(Paragraph("<b>Q: What happens if Kafka is down?</b>", st["BulletBody"]))
    story.append(Paragraph(
        "A: API can still persist REQUESTED deploys; outbox retries when Kafka recovers. In-flight waves pause safely; "
        "no silent applies. Critical alerts fire on outbox lag.",
        st["Body"]
    ))
    story.append(Paragraph("<b>Q: How do you prevent a bad global config push?</b>", st["BulletBody"]))
    story.append(Paragraph(
        "A: Environment freeze windows, risk-tier canary mandates, change tickets for prod, blast-radius limits "
        "(max % concurrent fleets), and automatic rollback on SLO burn.",
        st["Body"]
    ))
    story.append(Paragraph("<b>Q: Why Java/Spring for the control plane?</b>", st["BulletBody"]))
    story.append(Paragraph(
        "A: Strong ecosystem for security, Kafka, and enterprise ops; matches team skills; mature observability "
        "instrumentation; proven under compliance constraints—while adapters can still target polyglot runtimes.",
        st["Body"]
    ))

    story.append(PageBreak())

    # ===== 19. ONE-PAGE SUMMARY =====
    story.append(Paragraph("19. One-Page Pitch (memorize verbatim)", st["Section"]))
    story.append(Paragraph(
        "“At JPMorgan I worked on high-volume distributed services where safe change was the product. "
        "I framed that work as DeployForge: a managed application deployment and fleet control plane—very "
        "aligned to Amazon MAP. We exposed REST APIs for desired state, orchestrated rollouts over Kafka "
        "with transactional outbox and idempotent apply commands—cutting duplicate side effects by about 90%. "
        "I helped containerize critical modules onto Kubernetes with Terraform, shrinking deploy time roughly "
        "80% and compute cost about 25%. We hardened CD in Jenkins and raised coverage from 65% to 88%, "
        "dropping bug escapes ~45%. Security used OAuth2, Vault, and mTLS. Observability with Datadog/Grafana "
        "cut detection time over 50%, and I prototyped a GenAI ops assistant that sped triage about 30%. "
        "The system is multi-tiered: API, async orchestrators, fleet reconciler, and pluggable adapters for "
        "Kubernetes and Lambda. Happy to whiteboard the rollout state machine or the idempotency design.”",
        st["Body"]
    ))

    # ===== 20. APPENDIX =====
    story.append(Paragraph("20. Appendix – Mapping Checklist Before Interviews", st["Section"]))
    for line in [
        "Can I draw DeployForge in &lt;2 minutes with clear data flow?",
        "Can I explain idempotency key + outbox without hand-waving?",
        "Can I connect each resume metric to a platform component?",
        "Can I name two tradeoffs and one failure mode for each major component?",
        "Can I map 4–5 Leadership Principles to concrete DeployForge actions?",
        "Can I answer “Why Amazon MAP?” using this project’s language (CD, fleet scaling, containers/serverless platform)?",
        "Have I prepared one coding follow-up (e.g., implement idempotent apply or rate-limited wave scheduler)?",
    ]:
        story.append(bullet(line, st["BulletBody"]))

    story.append(Spacer(1, 0.25 * inch))
    story.append(HRFlowable(width="100%", thickness=1, color=TEAL, spaceBefore=8, spaceAfter=10))
    story.append(Paragraph(
        "<b>Bottom line:</b> The single closest job description is <b>Amazon SDE II – Managed Applications Platform</b>. "
        "DeployForge is purpose-built so your JPMorgan Spring Boot / Kafka / Kubernetes / CI-CD / security / "
        "observability experience reads as platform engineering ownership, not just feature service work.",
        st["Body"]
    ))
    story.append(Spacer(1, 0.15 * inch))
    story.append(Paragraph(
        "Document prepared for interview preparation • Based on public Amazon MAP JD themes and candidate resume content • "
        "Project is a realistic synthetic framing of production experience for storytelling and system design practice.",
        st["Small"]
    ))

    doc.build(story, onFirstPage=header_footer, onLaterPages=header_footer)
    print(f"Wrote {OUTPUT}")


if __name__ == "__main__":
    build()
