"""
AI Proposal Generator
=====================
A beginner-friendly Streamlit tool that generates professional client proposals
using the Google Gemini API with multi-model fallback for maximum reliability.
"""

import io
import os
import textwrap
import time
from datetime import datetime, timedelta

import streamlit as st
from google import genai
from google.genai import types
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT, TA_RIGHT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm, mm
from reportlab.platypus import (
    HRFlowable,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

# ──────────────────────────────────────────────────────────────────────────────
# PAGE CONFIG
# ──────────────────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="AI Proposal Generator",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ──────────────────────────────────────────────────────────────────────────────
# CUSTOM CSS  –  White, clean, beginner-friendly theme
# ──────────────────────────────────────────────────────────────────────────────
st.markdown(
    """
<style>
/* ── Global ── */
html, body, [class*="css"] {
    font-family: 'Segoe UI', system-ui, sans-serif;
    background-color: #FFFFFF;
    color: #1A1A2E;
}

/* ── Sidebar ── */
[data-testid="stSidebar"] {
    background: linear-gradient(160deg, #1A1A2E 0%, #16213E 60%, #0F3460 100%);
    color: #FFFFFF;
}
[data-testid="stSidebar"] * { color: #FFFFFF !important; }
[data-testid="stSidebar"] .stSelectbox label,
[data-testid="stSidebar"] .stTextInput label,
[data-testid="stSidebar"] .stNumberInput label,
[data-testid="stSidebar"] .stMultiSelect label { color: #CBD5E1 !important; }

/* ── Main area ── */
.main .block-container { padding: 2rem 2.5rem; max-width: 1100px; }

/* ── Hero banner ── */
.hero-banner {
    background: linear-gradient(135deg, #1A1A2E 0%, #0F3460 50%, #533483 100%);
    color: white;
    padding: 2.5rem 2rem;
    border-radius: 16px;
    text-align: center;
    margin-bottom: 2rem;
    box-shadow: 0 8px 32px rgba(15,52,96,0.25);
}
.hero-banner h1 { font-size: 2.4rem; font-weight: 800; margin: 0 0 0.4rem 0; }
.hero-banner p  { font-size: 1.1rem; opacity: 0.85; margin: 0; }

/* ── Section cards ── */
.section-card {
    background: #F8FAFC;
    border: 1px solid #E2E8F0;
    border-radius: 12px;
    padding: 1.5rem;
    margin-bottom: 1.5rem;
    box-shadow: 0 2px 8px rgba(0,0,0,0.04);
}
.section-title {
    font-size: 1.1rem;
    font-weight: 700;
    color: #0F3460;
    margin-bottom: 1rem;
    display: flex;
    align-items: center;
    gap: 0.5rem;
}

/* ── Proposal output ── */
.proposal-output {
    background: #FFFFFF;
    border: 2px solid #E2E8F0;
    border-left: 5px solid #0F3460;
    border-radius: 12px;
    padding: 2rem;
    line-height: 1.8;
    white-space: pre-wrap;
    font-size: 0.95rem;
}

/* ── Status badge ── */
.status-badge {
    display: inline-block;
    padding: 0.25rem 0.75rem;
    border-radius: 20px;
    font-size: 0.8rem;
    font-weight: 600;
}
.status-success { background: #DCFCE7; color: #166534; }
.status-warning { background: #FEF9C3; color: #854D0E; }
.status-error   { background: #FEE2E2; color: #991B1B; }

/* ── Metric cards ── */
.metric-row { display: flex; gap: 1rem; margin-bottom: 1.5rem; flex-wrap: wrap; }
.metric-card {
    flex: 1; min-width: 140px;
    background: linear-gradient(135deg, #0F3460, #533483);
    color: white;
    padding: 1rem;
    border-radius: 10px;
    text-align: center;
}
.metric-card .metric-val { font-size: 1.6rem; font-weight: 800; }
.metric-card .metric-lbl { font-size: 0.75rem; opacity: 0.8; margin-top: 0.2rem; }

/* ── Buttons ── */
.stButton > button {
    background: linear-gradient(135deg, #0F3460, #533483);
    color: white;
    border: none;
    border-radius: 8px;
    font-weight: 600;
    padding: 0.6rem 1.5rem;
    transition: all 0.2s;
}
.stButton > button:hover {
    transform: translateY(-2px);
    box-shadow: 0 6px 20px rgba(15,52,96,0.35);
}

/* ── Download button ── */
.stDownloadButton > button {
    background: linear-gradient(135deg, #059669, #10B981) !important;
    color: white !important;
    border: none !important;
    border-radius: 8px !important;
    font-weight: 600 !important;
}

/* ── Info boxes ── */
.info-box {
    background: #EFF6FF;
    border: 1px solid #BFDBFE;
    border-radius: 8px;
    padding: 0.9rem 1rem;
    font-size: 0.88rem;
    color: #1E40AF;
    margin-bottom: 1rem;
}

/* ── Step indicators ── */
.step-indicator {
    display: flex;
    align-items: center;
    gap: 0.5rem;
    padding: 0.5rem 0;
    font-size: 0.9rem;
    color: #64748B;
}
.step-num {
    width: 26px; height: 26px;
    background: #0F3460;
    color: white;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 0.75rem;
    font-weight: 700;
    flex-shrink: 0;
}
</style>
""",
    unsafe_allow_html=True,
)

# ──────────────────────────────────────────────────────────────────────────────
# CONSTANTS
# ──────────────────────────────────────────────────────────────────────────────
# Preferred model priority list – app auto-discovers working ones at runtime
# so it NEVER breaks even when Google deprecates a model.
PREFERRED_MODELS = [
    "gemini-2.5-flash",
    "gemini-2.5-flash-preview-05-20",
    "gemini-2.5-flash-lite",
    "gemini-2.0-flash",
    "gemini-2.0-flash-lite",
    "gemini-1.5-flash-latest",
    "gemini-1.5-flash",
    "gemini-1.5-flash-002",
    "gemini-1.5-pro",
    "gemini-3.5-flash",
    "gemini-3.5-flash-lite",
]

SERVICES_LIST = [
    "🌐 Web Development",
    "📱 Mobile App Development",
    "🎨 UI/UX Design",
    "🤖 AI / Machine Learning",
    "☁️ Cloud & DevOps",
    "🛡️ Cybersecurity Audit",
    "📊 Data Analytics & BI",
    "🔗 API Integration",
    "🛒 E-Commerce Solutions",
    "📝 Content Management System",
    "📧 Email Marketing Automation",
    "🔍 SEO & Digital Marketing",
    "📡 IoT Solutions",
    "🧪 QA & Testing Services",
    "🎓 Training & Consultation",
]

CURRENCY_SYMBOLS = {"USD ($)": "$", "EUR (€)": "€", "GBP (£)": "£", "INR (₹)": "₹", "AED (د.إ)": "د.إ"}

TONE_OPTIONS = ["Professional & Formal", "Friendly & Conversational", "Bold & Innovative", "Concise & Direct"]

INDUSTRY_OPTIONS = [
    "Technology / Software",
    "Healthcare / MedTech",
    "Finance / FinTech",
    "Retail / E-Commerce",
    "Education / EdTech",
    "Manufacturing",
    "Real Estate",
    "Media & Entertainment",
    "Hospitality & Tourism",
    "Non-Profit / NGO",
    "Government / Public Sector",
    "Other",
]

# ──────────────────────────────────────────────────────────────────────────────
# GEMINI CLIENT  –  multi-model fallback
# ──────────────────────────────────────────────────────────────────────────────

@st.cache_resource(show_spinner=False)
def get_client(api_key: str):
    """Create and cache a Gemini client using v1beta (supports all model generations)."""
    return genai.Client(
        api_key=api_key,
        http_options=types.HttpOptions(api_version="v1beta"),
    )


@st.cache_data(show_spinner=False, ttl=3600)
def discover_available_models(_client, api_key: str) -> list[str]:
    """
    Query the API and return model IDs that support generateContent,
    ordered by our preferred priority list first, then any extras.
    Result is cached for 1 hour so it doesn't slow down every run.
    """
    try:
        live_models = {
            m.name.replace("models/", "")
            for m in _client.models.list()
            if m.supported_actions and "generateContent" in m.supported_actions
        }
    except Exception:
        # If listing fails, fall back to static preferred list
        return PREFERRED_MODELS

    # Put preferred models first (in priority order), then remaining live models
    ordered = [m for m in PREFERRED_MODELS if m in live_models]
    extras  = [m for m in live_models if m not in PREFERRED_MODELS and "flash" in m]
    return ordered + sorted(extras) if ordered else PREFERRED_MODELS


def generate_with_fallback(client, prompt: str, api_key: str, max_tokens: int = 8192) -> tuple[str, str]:
    """
    Permanently-safe generator:
    1. Discovers all currently-live models from the API (cached 1 hr).
    2. Tries them in priority order.
    3. Skips 404 / deprecated models silently.
    Returns (generated_text, model_name_used).
    Raises RuntimeError only when every model fails.
    """
    models_to_try = discover_available_models(client, api_key)

    errors = {}
    for model_id in models_to_try:
        try:
            response = client.models.generate_content(
                model=model_id,
                contents=prompt,
                config=types.GenerateContentConfig(
                    max_output_tokens=max_tokens,
                    temperature=0.7,
                    top_p=0.95,
                ),
            )
            return response.text, model_id
        except Exception as exc:
            err_str = str(exc)
            errors[model_id] = err_str
            # Only wait if NOT a 404 (no point pausing for permanently-gone models)
            if "404" not in err_str and "NOT_FOUND" not in err_str:
                time.sleep(0.3)
            continue

    # All failed – build a helpful error summary
    summary = "\n".join(f"  • {m}: {e[:80]}" for m, e in list(errors.items())[:5])
    raise RuntimeError(
        f"All {len(models_to_try)} models failed.\n{summary}\n"
        "→ Check your API key or visit https://aistudio.google.com"
    )


# ──────────────────────────────────────────────────────────────────────────────
# PROMPT BUILDER
# ──────────────────────────────────────────────────────────────────────────────

def build_prompt(data: dict) -> str:
    services_str = "\n  - ".join(data["services"])
    due_date = (datetime.today() + timedelta(days=data["duration_days"])).strftime("%B %d, %Y")
    today_str = datetime.today().strftime("%B %d, %Y")

    return textwrap.dedent(f"""
    You are a world-class business proposal writer. Generate a **complete, professional, and highly detailed** client proposal in clean Markdown format.

    Use the following client and project information:

    ## Client Information
    - **Client Name:** {data["client_name"]}
    - **Client Company:** {data["client_company"]}
    - **Industry:** {data["industry"]}
    - **Business Description:** {data["business_description"]}
    - **Key Business Goals:** {data["goals"]}
    - **Target Audience:** {data["target_audience"]}

    ## Prepared By (Agency / Sender — use EXACTLY as given, do NOT change or invent)
    - **Agency / Your Name:** {data["sender_name"]}
    - **Email:** {data["sender_email"]}
    - **Website:** {data["sender_website"]}
    - **Phone:** {data["sender_phone"] or "Not provided"}

    ## Project Details
    - **Services Required:**
      - {services_str}
    - **Budget:** {data["currency"]}{data["budget"]:,}
    - **Project Duration:** {data["duration_days"]} days (Target Completion: {due_date})
    - **Proposal Date:** {today_str}
    - **Proposal Tone:** {data["tone"]}
    - **Special Requirements / Notes:** {data["special_notes"] or "None specified"}

    ## Output Requirements

    Generate the proposal with ALL of the following sections in order:

    1. **Cover Section** – Proposal title, date, "Prepared For: {data["client_name"]} | {data["client_company"]}", and "Prepared By: {data["sender_name"]} | {data["sender_email"]} | {data["sender_website"]}"
    2. **Executive Summary** – 2-3 paragraphs overview of the proposal
    3. **Understanding of Client Needs** – Show you understand their business and goals
    4. **Proposed Solution & Approach** – Detailed methodology and strategy
    5. **Scope of Work** – Itemized list of all deliverables for each service
    6. **Project Timeline** – Week-by-week or phase-based breakdown (use a Markdown table)
    7. **Pricing Breakdown** – Itemized cost table for each service/deliverable with subtotals and total (use {data["currency"]} {data["currency_code"]})
    8. **Team & Expertise** – Brief description of the team roles involved
    9. **Why Choose Us** – 4-5 compelling value propositions
    10. **Terms & Conditions** – Payment terms, revision policy, IP ownership, confidentiality
    11. **Call to Action** – Next steps to proceed; include contact details: {data["sender_email"]} / {data["sender_website"]}
    12. **Acceptance & Signature Block** – Fields for client and agency ({data["sender_name"]}) signatures

    Important formatting rules:
    - Use clean Markdown with **bold**, headers (##, ###), bullet points, and tables
    - Make the pricing table comprehensive and ensure it totals to approximately {data["currency"]}{data["budget"]:,}
    - Be specific, persuasive, and professional throughout
    - Include realistic timelines and deliverables
    - ALWAYS use the exact "Prepared By" details given above — never invent or change them
    - Do NOT include code blocks, HTML, or any non-proposal content
    """).strip()


# ──────────────────────────────────────────────────────────────────────────────
# PDF EXPORT  –  ReportLab
# ──────────────────────────────────────────────────────────────────────────────

def build_pdf(proposal_text: str, client_name: str, company_name: str,
              sender_name: str = "", sender_email: str = "",
              sender_website: str = "", sender_phone: str = "") -> bytes:
    """Convert markdown-ish proposal text to a styled PDF using ReportLab."""
    import re
    buffer = io.BytesIO()

    # ── Sanitizer: make any string safe for ReportLab's XML paragraph parser ──
    def sanitize(text: str) -> str:
        # 1. Replace self-closing <br> → <br/>  (ReportLab requires XHTML)
        text = re.sub(r"<br\s*/?>", "<br/>", text, flags=re.IGNORECASE)
        # 2. Remove ALL other HTML/XML tags that ReportLab doesn't support
        text = re.sub(r"<(?!/?(?:b|i|u|br|super|sub|font|strike|a)\b)[^>]+>", "", text)
        # 3. Unicode → safe ASCII equivalents
        text = (text
            .replace("\u2013", "-")   # en dash  –
            .replace("\u2014", "--")  # em dash  —
            .replace("\u2018", "'")   # left single quote  '
            .replace("\u2019", "'")   # right single quote '
            .replace("\u201c", '"')   # left double quote  "
            .replace("\u201d", '"')   # right double quote "
            .replace("\u2022", "-")   # bullet  •
            .replace("\u00a0", " ")   # non-breaking space
            .replace("\u2026", "...") # ellipsis …
            .replace("\u00e9", "e")   # é
            .replace("\u00e0", "a")   # à
            .replace("\u00fc", "u")   # ü
        )
        # 4. Encode anything else that is non-ASCII to its closest ASCII
        text = text.encode("ascii", errors="replace").decode("ascii")
        return text

    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=2 * cm,
        leftMargin=2 * cm,
        topMargin=2.5 * cm,
        bottomMargin=2 * cm,
        title=f"Proposal – {client_name}",
        author="AI Proposal Generator",
    )

    # ── Colour palette ──
    PRIMARY   = colors.HexColor("#0F3460")
    ACCENT    = colors.HexColor("#533483")
    LIGHT_BG  = colors.HexColor("#F8FAFC")
    TEXT      = colors.HexColor("#1A1A2E")
    MUTED     = colors.HexColor("#64748B")
    WHITE     = colors.white

    # ── Styles ──
    styles = getSampleStyleSheet()

    def make_style(name, parent="Normal", **kw):
        return ParagraphStyle(name, parent=styles[parent], **kw)

    s_title   = make_style("ProposalTitle",   fontSize=28, textColor=WHITE,
                            alignment=TA_CENTER, fontName="Helvetica-Bold", leading=36)
    s_sub     = make_style("ProposalSubtitle",fontSize=13, textColor=colors.HexColor("#CBD5E1"),
                            alignment=TA_CENTER, fontName="Helvetica", leading=18)
    s_h2      = make_style("H2", fontSize=14, textColor=PRIMARY,
                            fontName="Helvetica-Bold", leading=20,
                            spaceBefore=14, spaceAfter=4)
    s_h3      = make_style("H3", fontSize=11, textColor=ACCENT,
                            fontName="Helvetica-Bold", leading=16,
                            spaceBefore=10, spaceAfter=2)
    s_body    = make_style("Body", fontSize=10, textColor=TEXT,
                            fontName="Helvetica", leading=15, spaceAfter=6)
    s_bullet  = make_style("Bullet", fontSize=10, textColor=TEXT,
                            fontName="Helvetica", leading=14,
                            leftIndent=16, spaceAfter=3)
    s_table   = make_style("TableCell", fontSize=9, textColor=TEXT,
                            fontName="Helvetica", leading=12)
    s_table_h = make_style("TableHeader", fontSize=9, textColor=WHITE,
                            fontName="Helvetica-Bold", leading=12, alignment=TA_CENTER)
    s_muted   = make_style("Muted", fontSize=9, textColor=MUTED,
                            fontName="Helvetica", leading=12, alignment=TA_CENTER)

    story = []

    # ── COVER PAGE ──
    cover_data = [[Paragraph("<b>Client Proposal</b>", s_title)]]
    cover_table = Table(cover_data, colWidths=[17 * cm])
    cover_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), PRIMARY),
        ("TOPPADDING",    (0, 0), (-1, -1), 40),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 10),
        ("LEFTPADDING",   (0, 0), (-1, -1), 20),
        ("RIGHTPADDING",  (0, 0), (-1, -1), 20),
    ]))
    story.append(cover_table)

    sub_data = [[Paragraph(f"Prepared for: <b>{client_name}</b> | {company_name}", s_sub)]]
    sub_table = Table(sub_data, colWidths=[17 * cm])
    sub_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), ACCENT),
        ("TOPPADDING",    (0, 0), (-1, -1), 12),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 12),
        ("LEFTPADDING",   (0, 0), (-1, -1), 20),
        ("RIGHTPADDING",  (0, 0), (-1, -1), 20),
    ]))
    story.append(sub_table)

    story.append(Spacer(1, 0.5 * cm))
    story.append(Paragraph(
        f"Date: {datetime.today().strftime('%B %d, %Y')}  |  Generated by AI Proposal Generator",
        s_muted,
    ))

    # ── Prepared By block ──
    if sender_name or sender_email or sender_website:
        prep_lines = ["<b>Prepared By:</b>"]
        if sender_name:    prep_lines.append(f"&nbsp;&nbsp;{sender_name}")
        if sender_email:   prep_lines.append(f"&nbsp;&nbsp;Email: {sender_email}")
        if sender_website: prep_lines.append(f"&nbsp;&nbsp;Website: {sender_website}")
        if sender_phone:   prep_lines.append(f"&nbsp;&nbsp;Phone: {sender_phone}")
        prep_data = [[Paragraph("<br/>".join(prep_lines), s_body)]]
        prep_table = Table(prep_data, colWidths=[17 * cm])
        prep_table.setStyle(TableStyle([
            ("BACKGROUND",    (0, 0), (-1, -1), colors.HexColor("#EFF6FF")),
            ("LINEAFTER",     (0, 0), (0, -1), 4, PRIMARY),
            ("TOPPADDING",    (0, 0), (-1, -1), 10),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 10),
            ("LEFTPADDING",   (0, 0), (-1, -1), 14),
            ("RIGHTPADDING",  (0, 0), (-1, -1), 14),
            ("ROUNDEDCORNERS", (0, 0), (-1, -1), [6, 6, 6, 6]),
        ]))
        story.append(Spacer(1, 0.3 * cm))
        story.append(prep_table)

    story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor("#E2E8F0"), spaceAfter=16))

    # ── BODY – parse lines ──
    lines = proposal_text.split("\n")
    table_rows: list = []
    in_table = False

    def flush_table():
        nonlocal table_rows, in_table
        if not table_rows:
            in_table = False
            return
        col_count = max(len(r) for r in table_rows)
        padded = [r + [""] * (col_count - len(r)) for r in table_rows]
        pdf_rows = []
        for i, row in enumerate(padded):
            pdf_row = []
            for cell in row:
                txt = sanitize(re.sub(r"\*\*(.+?)\*\*", r"\1", cell.strip()))
                if i == 0:
                    pdf_row.append(Paragraph(txt, s_table_h))
                else:
                    pdf_row.append(Paragraph(txt, s_table))
            pdf_rows.append(pdf_row)

        col_width = 17 * cm / col_count
        t = Table(pdf_rows, colWidths=[col_width] * col_count, repeatRows=1)
        t.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), PRIMARY),
            ("ROWBACKGROUNDS", (0, 1), (-1, -1), [WHITE, LIGHT_BG]),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#CBD5E1")),
            ("TOPPADDING",    (0, 0), (-1, -1), 6),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
            ("LEFTPADDING",   (0, 0), (-1, -1), 8),
            ("RIGHTPADDING",  (0, 0), (-1, -1), 8),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ]))
        story.append(t)
        story.append(Spacer(1, 0.3 * cm))
        table_rows.clear()
        in_table = False

    for line in lines:
        stripped = line.strip()

        # Markdown table row
        if stripped.startswith("|") and stripped.endswith("|"):
            cells = [c.strip() for c in stripped.strip("|").split("|")]
            if all(set(c.replace("-", "").replace(":", "").replace(" ", "")) == set() for c in cells):
                continue
            in_table = True
            table_rows.append(cells)
            continue
        else:
            if in_table:
                flush_table()

        if not stripped:
            story.append(Spacer(1, 0.2 * cm))
            continue

        if stripped.startswith("# "):
            text = sanitize(re.sub(r"\*\*(.+?)\*\*", r"\1", stripped[2:]))
            story.append(Paragraph(text, s_h2))
            story.append(HRFlowable(width="100%", thickness=1.5, color=PRIMARY, spaceAfter=6))
            continue

        if stripped.startswith("## "):
            text = sanitize(re.sub(r"\*\*(.+?)\*\*", r"\1", stripped[3:]))
            story.append(Paragraph(text, s_h2))
            story.append(HRFlowable(width="100%", thickness=0.75, color=colors.HexColor("#CBD5E1"), spaceAfter=4))
            continue

        if stripped.startswith("### "):
            text = sanitize(re.sub(r"\*\*(.+?)\*\*", r"\1", stripped[4:]))
            story.append(Paragraph(text, s_h3))
            continue

        if stripped.startswith(("- ", "* ", "• ")):
            text = sanitize(re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", stripped[2:]))
            story.append(Paragraph(f"&bull;&nbsp; {text}", s_bullet))
            continue

        nm = re.match(r"^(\d+)\.\s+(.*)", stripped)
        if nm:
            text = sanitize(re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", nm.group(2)))
            story.append(Paragraph(f"{nm.group(1)}.&nbsp; {text}", s_bullet))
            continue

        if stripped.startswith("**") and stripped.endswith("**"):
            text = sanitize(stripped.strip("*"))
            story.append(Paragraph(f"<b>{text}</b>", s_h3))
            continue

        # Normal paragraph – sanitize first, then XML-escape & and < >, then apply bold
        safe = sanitize(stripped)
        safe = safe.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        # Re-apply bold markup AFTER escaping (bold tags are safe XML)
        safe = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", safe)
        story.append(Paragraph(safe, s_body))

    if in_table:
        flush_table()

    # Footer
    story.append(Spacer(1, 1 * cm))
    story.append(HRFlowable(width="100%", thickness=0.5, color=colors.HexColor("#CBD5E1")))
    story.append(Spacer(1, 0.3 * cm))
    footer_parts = ["Confidential & Proprietary"]
    if sender_name:    footer_parts.insert(0, sender_name)
    if sender_email:   footer_parts.append(sender_email)
    if sender_website: footer_parts.append(sender_website)
    story.append(Paragraph(" • ".join(footer_parts), s_muted))

    doc.build(story)
    return buffer.getvalue()


# ──────────────────────────────────────────────────────────────────────────────
# SIDEBAR  –  API key & model info
# ──────────────────────────────────────────────────────────────────────────────

with st.sidebar:
    st.markdown("## ⚙️ Configuration")
    st.markdown("---")

    api_key = st.text_input(
        "🔑 Gemini API Key",
        type="password",
        placeholder="AIzaSy...",
        help="Get your free API key at https://aistudio.google.com",
    )

    st.markdown("---")
    st.markdown("### 🏢 Prepared By (Your Details)")
    st.caption("These appear on every proposal you generate — set them once, use forever.")

    sender_name    = st.text_input("Your Name / Agency Name", value="", placeholder="e.g. StrataCloud Solutions")
    sender_email   = st.text_input("Email",                   value="", placeholder="e.g. proposals@yourcompany.com")
    sender_website = st.text_input("Website",                 value="", placeholder="e.g. www.yourcompany.com")
    sender_phone   = st.text_input("Phone (optional)",        value="", placeholder="e.g. +1 (555) 123-4567")

    st.markdown("---")
    st.markdown("### 🤖 AI Models (Auto-Discovery)")
    st.markdown(
        '<p style="color:#94A3B8;font-size:0.8rem">'
        "Models are auto-discovered from your API key at runtime — "
        "app always uses the best available model and never breaks on deprecations."
        "</p>",
        unsafe_allow_html=True,
    )
    if api_key:
        try:
            _c = get_client(api_key)
            live = discover_available_models(_c, api_key)
            icons = ["🥇","🥈","🥉"] + ["✅"] * 20
            for icon, m in zip(icons, live[:6]):
                st.markdown(f"{icon} `{m}`")
            if len(live) > 6:
                st.caption(f"+ {len(live)-6} more available")
        except Exception:
            for m in PREFERRED_MODELS[:3]:
                st.markdown(f"⏳ `{m}`")
    else:
        st.caption("🔑 Enter API key to see live models")

    st.markdown("---")
    st.markdown("### 📋 How to Use")
    steps_sidebar = [
        ("1", "Enter your Gemini API key above"),
        ("2", "Fill in client & project details"),
        ("3", "Select required services"),
        ("4", "Set budget and timeline"),
        ("5", "Click Generate Proposal"),
        ("6", "Review and export as PDF"),
    ]
    for num, step in steps_sidebar:
        st.markdown(
            f'<div class="step-indicator">'
            f'<div class="step-num">{num}</div>'
            f'<span style="color:#94A3B8;font-size:0.85rem">{step}</span>'
            f"</div>",
            unsafe_allow_html=True,
        )

    st.markdown("---")
    st.markdown(
        '<p style="color:#64748B;font-size:0.75rem;text-align:center">'
        "AI Proposal Generator v1.0<br>Powered by Google Gemini API"
        "</p>",
        unsafe_allow_html=True,
    )


# ──────────────────────────────────────────────────────────────────────────────
# MAIN  –  Hero
# ──────────────────────────────────────────────────────────────────────────────

st.markdown(
    """
<div class="hero-banner">
  <h1>📄 AI Proposal Generator</h1>
  <p>Generate professional, detailed client proposals in seconds — powered by Google Gemini AI</p>
</div>
""",
    unsafe_allow_html=True,
)

if not api_key:
    st.markdown(
        '<div class="info-box">👈 Please enter your <strong>Gemini API Key</strong> in the sidebar to get started. '
        'Get a free key at <a href="https://aistudio.google.com" target="_blank">aistudio.google.com</a></div>',
        unsafe_allow_html=True,
    )

# ──────────────────────────────────────────────────────────────────────────────
# FORM  –  two-column layout
# ──────────────────────────────────────────────────────────────────────────────

col_left, col_right = st.columns([1, 1], gap="large")

with col_left:

    st.markdown('<div class="section-title">👤 Client Information</div>', unsafe_allow_html=True)
    client_name    = st.text_input("Client Name *", placeholder="e.g. John Smith")
    client_company = st.text_input("Company Name *", placeholder="e.g. Acme Corp Ltd.")
    industry       = st.selectbox("Industry *", INDUSTRY_OPTIONS)

    business_desc = st.text_area(
        "Business Description *",
        placeholder="Briefly describe the client's business, products/services, and market position...",
        height=100,
    )
    goals = st.text_area(
        "Key Business Goals *",
        placeholder="e.g. Launch a new e-commerce platform, increase online sales by 40%...",
        height=80,
    )
    target_audience = st.text_input(
        "Target Audience",
        placeholder="e.g. SMBs in the US, millennials aged 25-40...",
    )

    st.markdown("---")
    st.markdown('<div class="section-title">🛠️ Services Required</div>', unsafe_allow_html=True)
    selected_services = st.multiselect(
        "Select all applicable services *",
        SERVICES_LIST,
        placeholder="Choose one or more services...",
    )

    st.markdown("---")
    st.markdown('<div class="section-title">✍️ Proposal Preferences</div>', unsafe_allow_html=True)
    tone = st.selectbox("Proposal Tone", TONE_OPTIONS)
    special_notes = st.text_area(
        "Special Requirements / Notes",
        placeholder="Any specific requirements, tech stack preferences, compliance needs, etc.",
        height=80,
    )


with col_right:

    st.markdown('<div class="section-title">💰 Budget & Timeline</div>', unsafe_allow_html=True)

    currency_label  = st.selectbox("Currency", list(CURRENCY_SYMBOLS.keys()))
    currency_symbol = CURRENCY_SYMBOLS[currency_label]
    currency_code   = currency_label.split("(")[0].strip()

    budget = st.number_input(
        f"Total Budget ({currency_symbol})",
        min_value=500,
        max_value=10_000_000,
        value=15_000,
        step=500,
        format="%d",
    )

    duration_days = st.slider("Project Duration (days)", min_value=7, max_value=365, value=60, step=7)
    start_date = datetime.today()
    end_date   = start_date + timedelta(days=duration_days)
    st.caption(f"🗓️ Estimated: **{start_date.strftime('%b %d, %Y')}** → **{end_date.strftime('%b %d, %Y')}**")

    st.markdown("---")
    st.markdown("### 📊 Project Summary")

    daily_rate = budget / duration_days if duration_days else 0
    weeks      = round(duration_days / 7, 1)
    n_services = len(selected_services)

    st.markdown(
        f"""
<div class="metric-row">
  <div class="metric-card">
    <div class="metric-val">{currency_symbol}{budget:,}</div>
    <div class="metric-lbl">Total Budget</div>
  </div>
  <div class="metric-card">
    <div class="metric-val">{weeks}w</div>
    <div class="metric-lbl">Duration</div>
  </div>
  <div class="metric-card">
    <div class="metric-val">{n_services}</div>
    <div class="metric-lbl">Services</div>
  </div>
  <div class="metric-card">
    <div class="metric-val">{currency_symbol}{daily_rate:,.0f}</div>
    <div class="metric-lbl">Daily Rate</div>
  </div>
</div>
""",
        unsafe_allow_html=True,
    )

    st.markdown("### ✅ Readiness Checklist")
    checks = {
        "Client name entered":   bool(client_name),
        "Company name entered":  bool(client_company),
        "Business described":    bool(business_desc),
        "Goals defined":         bool(goals),
        "Services selected":     bool(selected_services),
        "API key provided":      bool(api_key),
    }
    all_ready = all(checks.values())
    for label, ok in checks.items():
        icon = "✅" if ok else "⬜"
        st.markdown(f"{icon} {label}")

    if not all_ready:
        st.warning("⚠️ Complete all required fields to generate your proposal.")

# ──────────────────────────────────────────────────────────────────────────────
# GENERATE BUTTON
# ──────────────────────────────────────────────────────────────────────────────

st.markdown("---")
_, btn_col, _ = st.columns([1, 2, 1])
with btn_col:
    generate_clicked = st.button(
        "🚀 Generate AI Proposal",
        disabled=not all_ready,
        use_container_width=True,
    )

# ──────────────────────────────────────────────────────────────────────────────
# GENERATION
# ──────────────────────────────────────────────────────────────────────────────

if generate_clicked and all_ready:
    form_data = {
        "client_name":          client_name,
        "client_company":       client_company,
        "industry":             industry,
        "business_description": business_desc,
        "goals":                goals,
        "target_audience":      target_audience or "General market",
        "services":             [s.split(" ", 1)[1] for s in selected_services],
        "budget":               budget,
        "currency":             currency_symbol,
        "currency_code":        currency_code,
        "duration_days":        duration_days,
        "tone":                 tone,
        "special_notes":        special_notes,
        # ── Sender (Prepared By) — fixed, never AI-invented ──
        "sender_name":    sender_name    or "Your Agency Name",
        "sender_email":   sender_email   or "your@email.com",
        "sender_website": sender_website or "www.yourwebsite.com",
        "sender_phone":   sender_phone,
    }

    prompt = build_prompt(form_data)

    with st.spinner("🤖 AI is crafting your proposal… This may take 15-30 seconds."):
        try:
            client_obj = get_client(api_key)
            proposal_text, model_used = generate_with_fallback(client_obj, prompt, api_key)
            st.session_state["proposal_text"] = proposal_text
            st.session_state["model_used"]    = model_used
            st.session_state["form_data"]     = form_data
            st.session_state["generated_at"]  = datetime.now().strftime("%Y-%m-%d %H:%M")
            st.success(f"✅ Proposal generated successfully using **{model_used}**")
        except Exception as e:
            st.error(f"❌ Generation failed: {e}")
            st.info("💡 Check your API key and internet connection, then try again.")


# ──────────────────────────────────────────────────────────────────────────────
# OUTPUT
# ──────────────────────────────────────────────────────────────────────────────

if "proposal_text" in st.session_state:
    proposal_text = st.session_state["proposal_text"]
    form_data     = st.session_state["form_data"]
    model_used    = st.session_state["model_used"]

    st.markdown("---")
    st.markdown("## 📄 Generated Proposal")

    meta_col1, meta_col2, meta_col3 = st.columns(3)
    with meta_col1:
        st.markdown(
            '<span class="status-badge status-success">✅ Generated</span>',
            unsafe_allow_html=True,
        )
    with meta_col2:
        st.caption(f"🤖 Model: `{model_used}`")
    with meta_col3:
        st.caption(f"🕐 {st.session_state.get('generated_at', '')}")

    tab_preview, tab_raw = st.tabs(["📋 Formatted Preview", "📝 Raw Markdown"])

    with tab_preview:
        st.markdown(proposal_text)

    with tab_raw:
        st.code(proposal_text, language="markdown")

    st.markdown("---")
    st.markdown("### 📥 Export Your Proposal")

    exp_col1, exp_col2, exp_col3 = st.columns(3)

    with exp_col1:
        try:
            pdf_bytes = build_pdf(
                proposal_text,
                form_data["client_name"],
                form_data["client_company"],
                sender_name    = form_data.get("sender_name", ""),
                sender_email   = form_data.get("sender_email", ""),
                sender_website = form_data.get("sender_website", ""),
                sender_phone   = form_data.get("sender_phone", ""),
            )
            safe_name = form_data["client_name"].replace(" ", "_")
            st.download_button(
                label="📥 Download PDF",
                data=pdf_bytes,
                file_name=f"Proposal_{safe_name}_{datetime.today().strftime('%Y%m%d')}.pdf",
                mime="application/pdf",
                use_container_width=True,
            )
        except Exception as e:
            st.error(f"PDF error: {e}")

    with exp_col2:
        safe_name = form_data["client_name"].replace(" ", "_")
        st.download_button(
            label="📝 Download Markdown",
            data=proposal_text.encode("utf-8"),
            file_name=f"Proposal_{safe_name}_{datetime.today().strftime('%Y%m%d')}.md",
            mime="text/markdown",
            use_container_width=True,
        )

    with exp_col3:
        st.download_button(
            label="📄 Download Text",
            data=proposal_text.encode("utf-8"),
            file_name=f"Proposal_{safe_name}_{datetime.today().strftime('%Y%m%d')}.txt",
            mime="text/plain",
            use_container_width=True,
        )

    st.markdown("---")
    regen_col, _ = st.columns([1, 3])
    with regen_col:
        if st.button("🔄 Regenerate Proposal", use_container_width=True):
            for key in ["proposal_text", "model_used", "form_data", "generated_at"]:
                st.session_state.pop(key, None)
            st.rerun()
