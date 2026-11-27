# 📄 AI Proposal Generator

> **Generate professional, detailed client proposals in seconds — powered by Google Gemini AI**

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=flat-square&logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-1.55%2B-red?style=flat-square&logo=streamlit)
![Gemini API](https://img.shields.io/badge/Google%20Gemini-API-orange?style=flat-square&logo=google)
![ReportLab](https://img.shields.io/badge/ReportLab-PDF%20Export-green?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-purple?style=flat-square)

---

## 📌 Table of Contents

- [What is This?](#-what-is-this)
- [Features](#-features)
- [How It Works](#-how-it-works)
- [Project Structure](#-project-structure)
- [Requirements](#-requirements)
- [Installation](#-installation)
- [Getting Your API Key](#-getting-your-gemini-api-key)
- [Running the App](#-running-the-app)
- [Using the App — Step by Step](#-using-the-app--step-by-step)
- [AI Model System](#-ai-model-system)
- [Proposal Sections Generated](#-proposal-sections-generated)
- [Export Options](#-export-options)
- [Troubleshooting](#-troubleshooting)
- [FAQ](#-faq)

---

## 🤔 What is This?

The **AI Proposal Generator** is a beginner-friendly web application that helps freelancers, agencies, and consultants create professional client proposals automatically using Google's Gemini AI.

Instead of spending hours writing a proposal from scratch, you simply:
1. Fill in a few details about your client and project
2. Click one button
3. Get a complete, professional proposal ready to send

It's like having a professional proposal writer available 24/7 — for free.

---

## ✨ Features

| Feature | Description |
|---------|-------------|
| 🤖 **AI-Powered Writing** | Google Gemini writes the entire proposal for you |
| 🔄 **Multi-Model Fallback** | Auto-discovers and tries multiple AI models — never fails |
| 📋 **15+ Service Categories** | Web dev, mobile, AI/ML, design, SEO, cloud, and more |
| 💱 **Multi-Currency** | Supports USD, EUR, GBP, INR, AED |
| 🎨 **White Clean Theme** | Professional, eye-friendly white UI design |
| 📥 **PDF Export** | Download a beautifully styled PDF proposal |
| 📝 **Markdown Export** | Download as Markdown for further editing |
| 📄 **Text Export** | Download as plain text |
| ✅ **Readiness Checklist** | Live checklist shows what's missing before generating |
| 📊 **Live Metrics** | Real-time budget, duration, and daily rate summary |
| 🔁 **Regenerate** | Generate a fresh version anytime with one click |

---

## 🔄 How It Works

```
┌─────────────────────────────────────────────────────────────────┐
│                      AI PROPOSAL GENERATOR                       │
└─────────────────────────────────────────────────────────────────┘

   You Enter                AI Generates              You Get
  ───────────              ─────────────             ─────────
  Client Name        →                         →   Executive Summary
  Company Details        Google Gemini             Project Scope
  Business Goals         (Auto-picks the           Deliverables List
  Services Needed         best available            Timeline Table
  Budget Amount           model from your           Pricing Breakdown
  Project Duration        API key)                  T&C Clauses
  Special Notes                                     Signature Block
                                                    + PDF Download
```

**Behind the scenes:**
1. Your inputs are assembled into a detailed AI prompt
2. The app connects to Google Gemini API using your key
3. It automatically discovers all models available to your account
4. The best working model generates your proposal
5. The result is formatted and displayed with export options

---

## 📁 Project Structure

```
proposal_generator/
│
├── app.py          ← Main application (the only file you need to run)
└── README.md       ← This file
```

> The app is intentionally kept as a single file for simplicity and ease of understanding.

---

## 🖥️ Requirements

Before running the app, make sure you have the following installed:

| Requirement | Version | Purpose |
|-------------|---------|---------|
| Python | 3.10 or higher | Programming language |
| Streamlit | 1.55+ | Web interface |
| google-genai | 3.0+ | Google Gemini AI SDK |
| reportlab | 4.0+ | PDF generation |

---

## ⚙️ Installation

### Step 1 — Make sure Python is installed

Open your terminal / command prompt and run:
```bash
python --version
```
You should see `Python 3.10.x` or higher. If not, download Python from [python.org](https://www.python.org/downloads/).

---

### Step 2 — Install the required packages

Copy and paste this single command into your terminal:

```bash
pip install streamlit google-genai reportlab
```

Wait for the installation to complete (usually 1–2 minutes).

---

### Step 3 — Verify installation

```bash
pip show streamlit google-genai reportlab
```

You should see version information for all three packages. If any are missing, re-run the install command.

---

## 🔑 Getting Your Gemini API Key

The app needs a **free** Google Gemini API key to work. Here's how to get one:

```
1. Go to  →  https://aistudio.google.com
2. Sign in with your Google account
3. Click "Get API Key" in the left sidebar
4. Click "Create API Key"
5. Copy the key (it starts with "AIzaSy...")
6. Paste it into the app's sidebar
```

> **Is it free?** Yes! Google provides a free tier with generous limits. You don't need a credit card.

> **Is it safe?** Your API key is entered directly into the app and is never stored anywhere. It lives only in your browser session.

---

## ▶️ Running the App

### Open your terminal and navigate to the project folder:

```bash
cd E:\antigravity_DC\proposal_generator
```

### Start the app:

```bash
streamlit run app.py
```

### The app opens automatically in your browser at:

```
http://localhost:8501
```

> If it doesn't open automatically, copy that URL and paste it into your browser.

### To stop the app:

Press `Ctrl + C` in the terminal.

---

## 📖 Using the App — Step by Step

### Step 1 — Enter Your API Key
> Look at the **left sidebar** and paste your Gemini API key in the "🔑 Gemini API Key" field.

---

### Step 2 — Fill in Client Information

| Field | What to Enter | Example |
|-------|--------------|---------|
| Client Name | Full name of your client | `Sarah Johnson` |
| Company Name | Their business name | `BrightPath Retail Ltd.` |
| Industry | Select from dropdown | `Retail / E-Commerce` |
| Business Description | What their business does | `Online fashion store targeting Gen-Z shoppers in India` |
| Key Business Goals | What they want to achieve | `Launch new mobile app, increase sales by 50%` |
| Target Audience | Who their customers are | `Women aged 18-30, fashion-conscious, mobile-first` |

---

### Step 3 — Select Services

Click the **"Select all applicable services"** dropdown and choose everything that applies to your project.

**Available services:**
- 🌐 Web Development
- 📱 Mobile App Development
- 🎨 UI/UX Design
- 🤖 AI / Machine Learning
- ☁️ Cloud & DevOps
- 🛡️ Cybersecurity Audit
- 📊 Data Analytics & BI
- 🔗 API Integration
- 🛒 E-Commerce Solutions
- 📝 Content Management System
- 📧 Email Marketing Automation
- 🔍 SEO & Digital Marketing
- 📡 IoT Solutions
- 🧪 QA & Testing Services
- 🎓 Training & Consultation

---

### Step 4 — Set Budget & Timeline

| Setting | How to Set | Notes |
|---------|-----------|-------|
| Currency | Select from dropdown | USD, EUR, GBP, INR, AED |
| Total Budget | Type or use arrows | Minimum $500, any amount |
| Project Duration | Drag the slider | 7 days to 365 days |

The app instantly shows:
- 📅 Start and end dates
- 💰 Daily rate calculation
- 📊 Project summary cards

---

### Step 5 — Proposal Preferences

- **Tone** — Choose how the proposal should sound:
  - `Professional & Formal` — Corporate, serious tone
  - `Friendly & Conversational` — Warm, approachable tone
  - `Bold & Innovative` — Dynamic, forward-thinking tone
  - `Concise & Direct` — Brief, no-fluff tone

- **Special Notes** — Any extra requirements (optional):
  - Tech stack preferences (e.g., "Must use React and Node.js")
  - Compliance requirements (e.g., "GDPR compliant")
  - Design preferences, deadlines, etc.

---

### Step 6 — Check the Readiness Checklist

Before generating, verify all items show ✅ in the right panel:

```
✅ Client name entered
✅ Company name entered
✅ Business described
✅ Goals defined
✅ Services selected
✅ API key provided
```

If any show ⬜, fill in the missing field.

---

### Step 7 — Generate!

Click the big **"🚀 Generate AI Proposal"** button in the center.

- Wait 15–30 seconds while the AI writes your proposal
- A success message shows which AI model was used
- Your complete proposal appears below

---

### Step 8 — Review & Export

**Two viewing tabs:**
- **📋 Formatted Preview** — Beautifully rendered with headers, tables, and formatting
- **📝 Raw Markdown** — The source text if you want to copy or edit it

**Three download options:**

| Button | Format | Best For |
|--------|--------|---------|
| 📥 Download PDF | .pdf | Sending to clients |
| 📝 Download Markdown | .md | Editing in Notion, Obsidian, etc. |
| 📄 Download Text | .txt | Pasting into Word, email, etc. |

---

## 🤖 AI Model System

The app uses a **smart, permanent auto-discovery system** that never breaks when Google updates their models.

### How Auto-Discovery Works

```
On every run:
  1. Query Google API → Get list of ALL currently live models
  2. Sort by our priority order (best models first)
  3. Try model #1 → Success? Use it. 404 or error? Skip silently.
  4. Try model #2 → Success? Use it. Error? Skip.
  5. Continue until one works
  6. Cache the working model list for 1 hour (for speed)
```

### Why This Is Better Than a Fixed List

| Old Approach | New Approach |
|-------------|-------------|
| Hardcoded model names | Auto-discovers from API |
| Breaks when Google deprecates a model | Silently skips deprecated models |
| Needs manual code updates | Zero maintenance needed |
| Tries 3 models max | Tries ALL available models |

### Priority Order (what it prefers)

```
1st Choice  →  gemini-2.5-flash
2nd Choice  →  gemini-2.5-flash-preview-05-20
3rd Choice  →  gemini-2.5-flash-lite
4th Choice  →  gemini-2.0-flash
5th Choice  →  gemini-2.0-flash-lite
... and so on (any new Google model is auto-included)
```

---

## 📋 Proposal Sections Generated

Every generated proposal includes all of these sections:

| # | Section | What It Contains |
|---|---------|-----------------|
| 1 | **Cover Section** | Proposal title, date, prepared for/by |
| 2 | **Executive Summary** | 2-3 paragraph overview |
| 3 | **Understanding of Client Needs** | Shows AI understands the business |
| 4 | **Proposed Solution & Approach** | Detailed methodology and strategy |
| 5 | **Scope of Work** | Itemized deliverables per service |
| 6 | **Project Timeline** | Phase-by-phase table with weeks |
| 7 | **Pricing Breakdown** | Itemized cost table with totals |
| 8 | **Team & Expertise** | Team roles and responsibilities |
| 9 | **Why Choose Us** | 4–5 value propositions |
| 10 | **Terms & Conditions** | Payment, revisions, IP, NDA |
| 11 | **Call to Action** | Next steps for the client |
| 12 | **Signature Block** | Client and agency signature fields |

---

## 📥 Export Options

### PDF Export
The PDF is professionally styled with:
- Dark blue cover header with client name
- Section headers with dividing lines
- Styled tables with alternating row colors
- Bullet points and numbered lists
- Footer with confidentiality notice

**File naming:** `Proposal_ClientName_YYYYMMDD.pdf`

### Markdown Export
Perfect for:
- Pasting into Notion, Obsidian, or Confluence
- Opening in VS Code for editing
- Converting to other formats

### Text Export
Perfect for:
- Pasting into Microsoft Word
- Copying into an email
- Quick plain-text sharing

---

## 🛠️ Troubleshooting

### ❌ "No API key was provided"
**Fix:** Enter your Gemini API key in the left sidebar before clicking Generate.

---

### ❌ "All models failed" or 404 errors
**Fix:** The app now auto-discovers models. If this still happens:
1. Check your internet connection
2. Verify your API key is correct (starts with `AIzaSy`)
3. Make sure your API key hasn't been deleted or expired
4. Visit [aistudio.google.com](https://aistudio.google.com) to verify your key works

---

### ❌ App doesn't open in browser
**Fix:** Manually open your browser and go to:
```
http://localhost:8501
```

---

### ❌ "Module not found" error
**Fix:** Install the missing package:
```bash
pip install streamlit google-genai reportlab
```

---

### ❌ PDF download not working
**Fix:** Try the Markdown or Text download as an alternative. If PDF errors persist, check that `reportlab` is installed:
```bash
pip install reportlab
```

---

### ❌ Generation is very slow (> 60 seconds)
This can happen during peak API times. The app will still complete — just wait.
If it times out, click "🔄 Regenerate Proposal".

---

### ❌ Streamlit command not found
**Fix:**
```bash
python -m streamlit run app.py
```

---

## ❓ FAQ

**Q: Is this free to use?**
A: Yes. The app itself is free and open source. Google Gemini API has a free tier that's more than enough for generating proposals.

---

**Q: Does the app save my data anywhere?**
A: No. Everything runs locally on your computer. Your API key, client data, and generated proposals are never sent anywhere except to Google's AI API for generation.

---

**Q: Can I edit the proposal after it's generated?**
A: Yes. Download the Markdown or Text version and edit it in any text editor, Word, Notion, or similar tool.

---

**Q: What if I don't like the generated proposal?**
A: Click "🔄 Regenerate Proposal" to get a completely new version. Each generation is unique.

---

**Q: Can I use this for multiple clients?**
A: Absolutely. Just fill in new details and generate again. Each proposal is fully independent.

---

**Q: What languages does it support?**
A: The form is in English, but you can mention in "Special Notes" that you want the proposal written in another language (e.g., "Write the proposal in French") and the AI will comply.

---

**Q: How accurate is the pricing breakdown?**
A: The AI distributes your entered budget across the selected services in a realistic way. Always review and adjust the pricing before sending to a real client.

---

**Q: Can I add my company logo to the PDF?**
A: The current version does not support logo uploads. This can be added in a future version.

---

## 👨‍💻 Built With

| Technology | Role |
|-----------|------|
| **Python 3.10+** | Core programming language |
| **Streamlit** | Web application framework |
| **Google Gemini API** | AI content generation |
| **google-genai SDK** | Official Python SDK for Gemini |
| **ReportLab** | PDF generation and styling |

---

## 📃 License

This project is open source and available under the [MIT License](https://opensource.org/licenses/MIT).
You are free to use, modify, and distribute it for personal or commercial purposes.

---

<div align="center">

**Made with ❤️ using Google Gemini AI + Streamlit**

*If this tool saves you time, consider starring the project!*

</div>
