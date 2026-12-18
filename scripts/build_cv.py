#!/usr/bin/env python3
"""Build the downloadable CV PDF.

Single column, US-resume shape on A4. Every number in here is sourced -- see
SOURCES at the bottom. Nothing is inferred or rounded up; if a figure could not
be verified it is left out rather than estimated.

    pip install fpdf2 && python3 scripts/build_cv.py
"""

from pathlib import Path
from fpdf import FPDF

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "cv" / "Jan_Grundl_CV.pdf"
import os
FONTS = Path(os.environ.get("CV_FONTS", "/usr/share/fonts/truetype/lato"))

INK = (26, 26, 23)
SOFT = (74, 72, 66)
MUTED = (110, 107, 99)
ACCENT = (45, 90, 61)
RULE = (206, 202, 194)

NAME = "Jan Victornino Grundl"
TAGLINE = "Software Engineer · M.Sc. Computer Science student · Python, embedded & IoT, applied AI"
CONTACT = [
    ("janvictorninogrundl@gmail.com", "mailto:janvictorninogrundl@gmail.com"),
    ("jangrundl.de", "https://www.jangrundl.de"),
    ("github.com/jg512", "https://github.com/jg512"),
    ("linkedin.com/in/jan-victornino-grundl-722645357",
     "https://www.linkedin.com/in/jan-victornino-grundl-722645357/"),
    ("Rostock, Germany", None),
]

SUMMARY = (
    "Software engineer and computer science master's student in Rostock. Working as a research assistant on "
    "IoT sensor systems for animal health and as a software engineer replacing the management software of a "
    "920-berth marina; master's thesis at Fraunhofer IGD on an AI-based personal firewall against scams "
    "from January 2027. Open to full-time roles from January 2027. Comfortable from microcontroller firmware up to Django backends, and "
    "most interested in systems that have to keep working outside a demo."
)

EXPERIENCE = [
    dict(
        org="Fraunhofer IGD", url="https://www.igd.fraunhofer.de/",
        role="Master's thesis",
        when="From Jan 2027", where="Rostock, Germany",
        bullets=[
            "An AI-based \"personal firewall\" that helps older adults spot scam calls, phishing and manipulated images before they fall for them.",
            "Building a prototype that analyses language and images in real time, and testing with real users how fast and how usable it is.",
        ],
    ),
    dict(
        org="Yachthafenresidenz Hohe Düne", url="https://www.hohe-duene.de/",
        role="Software Engineer",
        when="Jul 2026 - Present", where="Rostock, Germany",
        bullets=[
            "Replacing the marina's old management software with a new system for berths, billing and the till, and moving the existing data into a new database. With 920 berths it is the largest marina in Mecklenburg-Vorpommern.",
            "Working out the requirements directly with the staff and the owner, then building it. The long-term idea is a digital twin of the marina.",
        ],
    ),
    dict(
        org="Fraunhofer IGD / University of Rostock", url="https://www.igd.fraunhofer.de/",
        role="Research Assistant · KI-TIERWOHL, work package AP 6",
        when="Feb 2026 - Present", where="Rostock, Germany",
        bullets=[
            "Building a \"smart jacket\" for calves that picks up breathing problems early from microphone and motion-sensor data, on Arduino and Raspberry Pi hardware.",
            "Looking after the IT setup for barn experiments at FBN Dummerstorf, for example the RFID readers that log how the animals move; data pipelines, annotation and ML workflows in PyTorch, OpenCV and CVAT.",
            "Part of KI-TIERWOHL, an EU-funded (ERDF) research consortium on animal welfare in Mecklenburg-Vorpommern.",
        ],
    ),
    dict(
        org="University of Rostock, Chair of Software Engineering",
        url="https://www.informatik.uni-rostock.de/lehrstuehle/am-institut-fuer-informatik-forts/software-engineering/",
        role="Research Assistant", when="Dec 2025 - Nov 2026", where="Rostock, Germany",
        bullets=[
            "Built and benchmarked AI agents that help developers find their way around legacy Python and Java codebases (AI4SE).",
            "Wrote a small tool that turns Java code into PlantUML diagrams and built the evaluation dataset; Python on the Hugging Face stack.",
        ],
    ),
    dict(
        org="University of Rostock, Juniorstudium", url="https://www.uni-rostock.de/studium/studienorientierung/juniorstudium/",
        role="Tutor", when="Sep 2026 - Present", where="Rostock, Germany",
        bullets=[
            "Teaching \"Introduction to Imperative Programming\" (C) to school students in the summer "
            "semester 2027.",
        ],
    ),
    dict(
        org="Ossinity GmbH", url="https://de.linkedin.com/company/ossinity",
        role="AI Helper", when="Feb 2026 - Jun 2026", where="Rostock, Germany",
        bullets=[
            "Helped build medical AI systems at a Rostock startup: prepared and annotated the datasets (MRI scans in 3D Slicer), then tested and benchmarked the models in Python.",
            "Started helping out informally before the official start; took on more responsibility as colleagues left before the company's insolvency.",
        ],
    ),
    dict(
        org="University of Rostock, Chair of Integrated Systems", url=None,
        role="Teaching Assistant", when="May 2025 - Nov 2025", where="Rostock, Germany",
        bullets=[
            "Planned and produced teaching videos on the basics of computer architecture.",
        ],
    ),
    dict(
        org="University of Rostock, Juniorstudium", url="https://www.uni-rostock.de/studium/studienorientierung/juniorstudium/",
        role="Tutor", when="Sep 2023 - Nov 2025", where="Rostock, Germany",
        bullets=[
            "Planned and taught courses for 30+ school students per semester: Introduction to Mathematics, "
            "Introduction to Programming (C and Python) and Logic.",
            "Wrote the course materials.",
        ],
    ),
]

PROJECTS = [
    dict(
        org="EDTH Berlin 2026, defence tech hackathon", url="https://github.com/jg512/drone-track-core-public",
        role="Drone tracking · 3rd place in the PLATH RF fingerprinting challenge", when="2026",
        bullets=[
            "Drone tracking: a Python library that finds and follows small drones with ordinary cameras. No GPU, a 140 KB "
            "neural network and Kalman-based 3D tracking across several cameras; ran on a Raspberry Pi 4 at the hackathon.",
            "RF fingerprinting: tells handheld FM radios apart from short I/Q recordings, with classical signal "
            "processing instead of a neural network.",
        ],
    ),
    dict(
        org="Summer of Solutions · The Future Living and Fraunhofer IGP", url="https://www.thefutureliving.com/summer-of-solutions-en/",
        role="Practice-transfer project with Nordwasser GmbH", when="Apr 2026 - Jul 2026",
        bullets=[
            "A university module with a real client: fleet telematics concept for 138 vehicles over OBD dongles, with the data kept in-house. Responsible for the technical side and data protection in a team of five.",
            "Delivered a 40+ page specification with a cost-benefit calculation, CO2 estimate and rollout plan, and pitched it to the company.",
        ],
    ),
    dict(
        org="AI Hackathon, Cheftreff Hamburg", url=None,
        role="Case by Finanz Informatik · Top 3 of the case", when="Apr 2026",
        bullets=[
            "\"Aline\", a prototype built in 24 hours that helps non-developers understand a codebase and turn a rough feature idea into Jira tickets or a pull request.",
        ],
    ),
]

OPEN_SOURCE = [
    dict(
        org="rfidpoll", url="https://github.com/FBN-Dummerstorf/rfidpoll",
        role="Published by FBN Dummerstorf, out of the KI-TIERWOHL project", when="2026",
        bullets=[
            "Reads FEIG OBID RFID readers over TCP and writes every detected tag to CSV; built for gapless "
            "capture, deduplicating across restarts. Runs as a systemd service with a YAML config and a "
            "mock reader for hardware-free testing.",
            "In use in a year-long animal behaviour study in the barn.",
        ],
    ),
    dict(
        org="ArbiterMed-MCP", url="https://github.com/jg512/ArbiterMed-MCP",
        role="MCP server for evidence-based medical research", when="2026",
        bullets=[
            "Extracts hazard ratios and p-values from studies as structured data and rates how directly a "
            "study answers the question asked (PICO directness). No dependencies.",
        ],
    ),
]

EDUCATION = [
    ("University of Rostock", "M.Sc. Computer Science, focus on cloud computing, cybersecurity and network "
     "security, AI, cyber-physical systems and computer architectures for AI",
     "Oct 2025 - Present", "Expected mid-2027"),
    ("University of Rostock", "B.Sc. Computer Science",
     "Oct 2020 - Oct 2025", "Thesis grade 1.3; extended while working to support family"),
    ("Schulcampus Evershagen, Rostock", "Abitur", "until Jun 2020", None),
]

SKILLS = [
    ("Languages", "Python, Java, C/C++, SQL, TypeScript"),
    ("ML & AI", "PyTorch, OpenCV, Hugging Face, LLM agents, MCP, ReAct prompting, CVAT"),
    ("Backend & Data", "Django, PostgreSQL, SQLite, MongoDB"),
    ("Embedded & Tools", "ESP32, Arduino, Raspberry Pi, Linux, Docker, Git"),
    ("Spoken", "German (native), English (C1)"),
]

VOLUNTEERING = (
    "NALA AI: open-source developer on AI-assisted water monitoring, shown at re:publica 2026. "
    "BYTE Challenge: free online STEM courses for disadvantaged school students, under the Gesellschaft "
    "für Informatik. Student council (StuRa), University of Rostock: elected faculty representative, 37th term, Digital Affairs committee. Member, Gesellschaft für Informatik e.V."
)

M = 15          # page margin, mm
LINE = 4.1      # body leading


class CV(FPDF):
    def footer(self):
        self.set_y(-12)
        self.set_font("Lato", "", 7.5)
        self.set_text_color(*MUTED)
        self.cell(0, 4, f"Jan Victornino Grundl  ·  page {self.page_no()} of {{nb}}", align="C")


def rule(pdf, gap_before=1.4, gap_after=1.8):
    pdf.ln(gap_before)
    pdf.set_draw_color(*RULE)
    pdf.set_line_width(0.25)
    y = pdf.get_y()
    pdf.line(M, y, pdf.w - M, y)
    pdf.ln(gap_after)


def section(pdf, title):
    if pdf.get_y() > pdf.h - 45:
        pdf.add_page()
    pdf.ln(2.2)
    pdf.set_font("Lato", "B", 9.5)
    pdf.set_text_color(*ACCENT)
    pdf.cell(0, 4.6, "  ".join(title.upper()), new_x="LMARGIN", new_y="NEXT")
    rule(pdf, gap_before=0.8, gap_after=2.0)


def entry(pdf, org, role, when, where=None, url=None, bullets=(), keep=26):
    """One experience/project block. `keep` mm of room needed before it starts."""
    if pdf.get_y() > pdf.h - keep:
        pdf.add_page()
    w = pdf.w - 2 * M

    pdf.set_font("Lato", "B", 10)
    pdf.set_text_color(*INK)
    pdf.cell(w * 0.66, 4.6, org, link=url or "")
    pdf.set_font("Lato", "", 8.8)
    pdf.set_text_color(*MUTED)
    pdf.cell(w * 0.34, 4.6, when, align="R", new_x="LMARGIN", new_y="NEXT")

    pdf.set_font("Lato", "I", 9.2)
    pdf.set_text_color(*SOFT)
    pdf.cell(w * 0.66, 4.4, role)
    if where:
        pdf.set_font("Lato", "I", 8.6)
        pdf.set_text_color(*MUTED)
        pdf.cell(w * 0.34, 4.4, where, align="R")
    pdf.ln(5.0)

    pdf.set_font("Lato", "", 9.2)
    pdf.set_text_color(*SOFT)
    for b in bullets:
        x0 = pdf.get_x()
        pdf.set_text_color(*ACCENT)
        pdf.cell(3.6, LINE, chr(0x2022))
        pdf.set_text_color(*SOFT)
        pdf.set_x(x0 + 3.6)
        pdf.multi_cell(w - 3.6, LINE, b, align="L", new_x="LMARGIN", new_y="NEXT")
        pdf.ln(0.5)
    pdf.ln(1.6)


def build():
    pdf = CV(format="A4", unit="mm")
    pdf.set_auto_page_break(auto=True, margin=16)
    pdf.set_margins(M, 13, M)
    for style, f in (("", "Lato-Regular.ttf"), ("B", "Lato-Bold.ttf"),
                     ("I", "Lato-Italic.ttf"), ("BI", "Lato-BoldItalic.ttf")):
        pdf.add_font("Lato", style, str(FONTS / f))
    pdf.set_title(f"{NAME} - CV")
    pdf.set_author(NAME)
    pdf.add_page()
    w = pdf.w - 2 * M

    # ---- header ----
    top = pdf.get_y()
    pdf.set_font("Lato", "B", 21)
    pdf.set_text_color(*INK)
    pdf.set_xy(M, top)
    pdf.cell(w * 0.55, 9, NAME, new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Lato", "", 9.6)
    pdf.set_text_color(*MUTED)
    pdf.set_x(M)
    pdf.cell(w * 0.55, 5, TAGLINE, new_x="LMARGIN", new_y="NEXT")
    left_end = pdf.get_y()

    y = top + 1.2
    for label, href in CONTACT:
        pdf.set_xy(M + w * 0.55, y)
        pdf.set_font("Lato", "", 8.4)
        pdf.set_text_color(*(ACCENT if href else MUTED))
        pdf.cell(w * 0.45, 4.3, label, align="R", link=href or "")
        y += 4.3
    pdf.set_y(max(left_end, y))

    rule(pdf, gap_before=1.6, gap_after=2.4)
    pdf.set_font("Lato", "", 9.3)
    pdf.set_text_color(*SOFT)
    pdf.multi_cell(w, LINE, SUMMARY, align="L", new_x="LMARGIN", new_y="NEXT")

    section(pdf, "Experience")
    for e in EXPERIENCE:
        entry(pdf, **e)

    section(pdf, "Projects & Competitions")
    for e in PROJECTS:
        entry(pdf, **e)

    section(pdf, "Open Source")
    for e in OPEN_SOURCE:
        entry(pdf, **e)

    section(pdf, "Education")
    for org, deg, when, note in EDUCATION:
        if pdf.get_y() > pdf.h - 26:
            pdf.add_page()
        pdf.set_font("Lato", "B", 10)
        pdf.set_text_color(*INK)
        pdf.cell(w * 0.66, 4.6, org)
        pdf.set_font("Lato", "", 8.8)
        pdf.set_text_color(*MUTED)
        pdf.cell(w * 0.34, 4.6, when, align="R", new_x="LMARGIN", new_y="NEXT")
        pdf.set_font("Lato", "I", 9.2)
        pdf.set_text_color(*SOFT)
        pdf.multi_cell(w, 4.4, deg, new_x="LMARGIN", new_y="NEXT")
        if note:
            pdf.set_font("Lato", "", 8.8)
            pdf.set_text_color(*MUTED)
            pdf.multi_cell(w, 4.0, note, new_x="LMARGIN", new_y="NEXT")
        pdf.ln(1.8)

    section(pdf, "Technical Skills")
    for label, val in SKILLS:
        if pdf.get_y() > pdf.h - 22:
            pdf.add_page()
        pdf.set_font("Lato", "B", 9)
        pdf.set_text_color(*INK)
        pdf.cell(30, LINE + 0.4, label)
        pdf.set_font("Lato", "", 9.2)
        pdf.set_text_color(*SOFT)
        pdf.multi_cell(w - 30, LINE + 0.4, val, new_x="LMARGIN", new_y="NEXT")

    section(pdf, "Volunteering")
    pdf.set_font("Lato", "", 9.2)
    pdf.set_text_color(*SOFT)
    pdf.multi_cell(w, LINE, VOLUNTEERING, align="L", new_x="LMARGIN", new_y="NEXT")

    OUT.parent.mkdir(parents=True, exist_ok=True)
    pdf.output(str(OUT))
    print(f"wrote {OUT.relative_to(ROOT)}  ({OUT.stat().st_size/1024:.0f} KB, {pdf.page_no()} pages)")


# SOURCES for every figure above, checked 2026-08-25:
#   EUR 5 million / ERDF / 8 work packages / AP 6 ...... ki-tierwohl.de, ki-tierwohl.de/efre,
#                                                        regierung-mv.de (EXF-25-1031..1038)
#   920 berths / marina size claims .................... Jan's LinkedIn profile, 2026-09-03
#   138 vehicles, 40+ page specification, team of 5 .... Jan's own CV (cv_jan_grundl.pdf)
#   13 practice partners, 60+ students ................. thefutureliving.com
#   Top 3 of the case .................................. Jan's LinkedIn profile, 2026-12-12
#   30+ pupils per semester ............................ Jan, this session
#   B.Sc. thesis grade 1.3 ............................ Jan's LinkedIn profile (B.Sc. final grade deliberately left out)
#   (updated 2026-11-20 from Jan's LinkedIn profile: new M.Sc. focus areas;
#    Fraunhofer IGD master's thesis, Juniorstudium tutor SoSe27, freelance web work,
#    Hohe Duene title/ERP-POS-MIS, AI4SE end date Nov 2026, StuRa term and committee)
#   EDTH: 140 KB CNN, no GPU, Pi 4 run .................. README of jg512/drone-track-core-public;
#   3rd place PLATH challenge .......................... confirmed by Jan, 2026-12-05
#   (updated 2026-12-12 from Jan's LinkedIn profile: title Software Engineer, thesis starts Jan 2027,
#    master's expected mid-2027, B.Sc. final grade and Spanish removed, Juniorstudium course list)
# Deliberately NOT claimed: "one of Germany's biggest private marinas" (no source says this);
# any Juniorstudium head-count (the university publishes none).

if __name__ == "__main__":
    build()
