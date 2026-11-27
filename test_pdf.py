"""
Standalone PDF test — extracts PDF helpers from app.py and runs them.
Run: python test_pdf.py
"""
import io, re, sys
from datetime import datetime, timedelta
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT, TA_RIGHT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm, mm
from reportlab.platypus import (
    BaseDocTemplate, Frame, HRFlowable, KeepTogether,
    PageBreak, PageTemplate, Paragraph, SimpleDocTemplate,
    Spacer, Table, TableStyle,
)

SERVICES = {
    "💻 Web Development":        {"rate": 150, "desc": "Full-stack web application development."},
    "🤖 AI/ML Integration":      {"rate": 200, "desc": "Machine learning model development."},
    "🎨 UI/UX Design":           {"rate": 120, "desc": "User interface design and prototyping."},
    "☁️ Cloud & DevOps":         {"rate": 160, "desc": "Cloud infrastructure setup."},
    "📊 Data Analytics":         {"rate": 140, "desc": "Business intelligence dashboards."},
    "📢 Digital Marketing":      {"rate": 100, "desc": "SEO, SEM, social media strategy."},
    "✍️ Content Writing":        {"rate": 80,  "desc": "Technical writing, copywriting."},
    "🔗 API Development":        {"rate": 145, "desc": "RESTful or GraphQL API design."},
    "📱 Mobile App Development": {"rate": 180, "desc": "Native or cross-platform mobile apps."},
    "🔒 Cybersecurity":          {"rate": 190, "desc": "Security audits, penetration testing."},
}

# Extract lines 327-1205 from app.py (the PDF helpers block)
lines = open("e:/antigravity_DC/proposal_generator/app.py", encoding="utf-8").readlines()
pdf_code = "".join(lines[326:1205])  # 0-indexed: line 327 = index 326

ns = {
    "__builtins__": __builtins__,
    "io": io, "re": re, "datetime": datetime, "timedelta": timedelta,
    "colors": colors,
    "TA_CENTER": TA_CENTER, "TA_JUSTIFY": TA_JUSTIFY,
    "TA_LEFT": TA_LEFT, "TA_RIGHT": TA_RIGHT,
    "A4": A4, "ParagraphStyle": ParagraphStyle,
    "getSampleStyleSheet": getSampleStyleSheet,
    "cm": cm, "mm": mm,
    "BaseDocTemplate": BaseDocTemplate, "Frame": Frame,
    "HRFlowable": HRFlowable, "KeepTogether": KeepTogether,
    "PageBreak": PageBreak, "PageTemplate": PageTemplate,
    "Paragraph": Paragraph, "SimpleDocTemplate": SimpleDocTemplate,
    "Spacer": Spacer, "Table": Table, "TableStyle": TableStyle,
    "SERVICES": SERVICES,
}
exec(pdf_code, ns)
export_pdf   = ns["export_pdf"]

SAMPLE = """
## Executive Summary

TechStart Inc. is seeking a reliable technology partner to design and build a next-generation
e-commerce platform with AI-powered recommendations. Acme Solutions Ltd. is uniquely positioned
to deliver this project through our deep expertise in web development and AI/ML integration.
We have successfully delivered 50+ similar platforms across the fintech and retail sectors.

## About Us

Acme Solutions Ltd. is a full-service digital agency founded in 2015, headquartered in New York.
Our team of 80+ specialists delivers cutting-edge solutions across web, mobile, cloud, and AI.
We pride ourselves on transparent communication, agile delivery, and measurable outcomes.

## Project Scope

### Web Development
We will build a scalable React frontend with a Node.js/Express backend, integrated with a
PostgreSQL database and deployed on AWS. The platform will support 100,000+ concurrent users.

### AI/ML Integration
A collaborative filtering recommendation engine will be developed using Python/TensorFlow,
providing personalised product suggestions that increase average order value by an estimated 25%.

## Deliverables

- Fully responsive web application (desktop + mobile)
- AI recommendation engine integrated into the product catalogue
- Admin dashboard for inventory and order management
- RESTful API documentation
- Deployment to production on AWS
- User training and handover documentation
- 30-day post-launch support

## Project Timeline

Week 1-2: Requirements gathering, tech stack finalisation, project plan sign-off.
Week 3-4: UI/UX wireframes and system architecture review.
Week 5-10: Core development sprints (frontend, backend, AI engine).
Week 11-14: QA, UAT, performance testing, client review.
Week 15-16: Deployment, training, go-live and handover.

## Pricing Breakdown

Pricing is calculated based on hours estimated per service and standard market rates.
The total investment does not exceed the agreed budget of $50,000.

## Why Choose Us

- **Proven Track Record**: 150+ successful projects delivered on time and within budget.
- **Dedicated Team**: A dedicated PM, 2 senior developers, 1 AI engineer, 1 QA engineer.
- **Agile Methodology**: Bi-weekly sprints with live demos ensure transparency throughout.
- **Post-Launch Support**: 30-day warranty and optional retainer packages available.
- **IP Ownership**: Full intellectual property is transferred to you upon final payment.

## Terms and Conditions

- Payment is due within 14 days of invoice.
- Up to 3 rounds of revisions per deliverable are included.
- Full IP ownership transfers to the client upon receipt of final payment.
- Both parties agree to maintain strict confidentiality of all project details.
- 30-day written notice is required for project cancellation.

## Next Steps

1. Review this proposal and reach out with any questions within 5 business days.
2. Schedule a kick-off call with Jane Smith to align on requirements.
3. Sign the service agreement and submit the 30% kickoff payment.
4. Project work commences within 3 business days of receipt.

## Closing

We are excited about the opportunity to partner with TechStart Inc.
Please reach out at jane@acme.com or +1 555 000 1234 at any time.
"""

DATA = {
    "client_name":    "John Doe",
    "client_company": "TechStart Inc.",
    "company_name":   "Acme Solutions Ltd.",
    "author_name":    "Jane Smith",
    "author_title":   "Senior Project Manager",
    "contact_email":  "jane@acme.com",
    "contact_phone":  "+1 555 000 1234",
    "services":       ["💻 Web Development", "🤖 AI/ML Integration"],
    "budget":         50000,
    "currency":       "$",
    "duration_weeks": 16,
    "duration_days":  112,
    "industry":       "Technology",
    "tone":           "Professional & Formal",
}

if __name__ == "__main__":
    print("Generating PDF...")
    pdf = export_pdf(SAMPLE, DATA)
    out = "e:/antigravity_DC/proposal_generator/test_output.pdf"
    with open(out, "wb") as f:
        f.write(pdf)
    print(f"SUCCESS — {len(pdf):,} bytes written to {out}")
