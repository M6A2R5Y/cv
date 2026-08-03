import os
from fpdf import FPDF

class ResumePDF(FPDF):
    def footer(self):
        self.set_y(-15)
        self.set_font("Helvetica", "I", 8)
        self.set_text_color(120, 120, 120)
        self.cell(0, 10, f"Page {self.page_no()}", 0, 0, "C")

def create_resume():
    pdf = ResumePDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()
    
    # Page setup
    pdf.set_margins(left=18, top=18, right=18)
    
    # ------------------ HEADER (NAME & CONTACT) ------------------
    pdf.set_y(15)
    pdf.set_font("Helvetica", "B", 20)
    pdf.set_text_color(26, 54, 93)  # Professional dark blue (Hex #1A365D)
    pdf.cell(0, 8, "MARY KINYANJUI", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(2)
    
    pdf.set_font("Helvetica", "B", 11)
    pdf.set_text_color(74, 85, 104)  # Charcoal (Hex #4A5568)
    pdf.cell(0, 6, "Junior Full-Stack Support Engineer", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(1)
    
    pdf.set_font("Helvetica", "", 9)
    pdf.set_text_color(113, 128, 150)  # Muted grey (Hex #718096)
    pdf.cell(0, 5, "Mombasa, Kenya (Willing to relocate to Nairobi) | +254 728 238567 | kinyanjuimary516@gmail.com | Portfolio: kinyanjuiportfolio.netlify.app", align="C", new_x="LMARGIN", new_y="NEXT")
    
    # Horizontal Rule
    pdf.ln(3)
    pdf.set_draw_color(226, 232, 240)  # Light border color
    pdf.set_line_width(0.5)
    pdf.line(18, pdf.get_y(), 192, pdf.get_y())
    pdf.ln(4)
    
    # Helper to add section headers
    def add_section_header(title):
        pdf.ln(2)
        pdf.set_font("Helvetica", "B", 12)
        pdf.set_text_color(26, 54, 93)
        pdf.cell(0, 6, title.upper(), new_x="LMARGIN", new_y="NEXT")
        pdf.ln(1)
        pdf.set_draw_color(26, 54, 93)
        pdf.set_line_width(1)
        pdf.line(18, pdf.get_y(), 192, pdf.get_y())
        pdf.ln(3)

    # ------------------ PERSONAL PROFILE ------------------
    add_section_header("Personal Profile")
    pdf.set_font("Helvetica", "", 9.5)
    pdf.set_text_color(45, 55, 72)  # Dark charcoal text
    profile_text = (
        "Detail-oriented Computer Science graduate with over 1.5 years of experience in technical customer "
        "support, case management, and system troubleshooting. Combines a solid academic foundation in "
        "software development (Python, Django, JavaScript, HTML/CSS) with hands-on experience resolving "
        "complex client and system issues under strict KPIs. Eager to leverage strong scripting skills "
        "(PowerShell/Bash) and hardware troubleshooting capabilities to excel as a Junior Full-Stack "
        "Support Engineer, handling both software support and IT infrastructure tasks."
    )
    pdf.multi_cell(0, 5, profile_text, new_x="LMARGIN", new_y="NEXT")
    
    # ------------------ KEY SKILLS & COMPETENCIES ------------------
    add_section_header("Key Skills & Competencies")
    skills = [
        ("Programming & Frameworks", "Python, Django (Basic), JavaScript, HTML5, CSS3, SQL & Relational Databases"),
        ("Scripting & Automation", "PowerShell, Bash scripting"),
        ("Operating Systems", "Windows OS, Linux (Ubuntu/Debian)"),
        ("IT Infrastructure & Hardware", "Basic Networking (Switches, IP Cameras, cabling), Hardware Troubleshooting, System Diagnostics"),
        ("Technical Support & Tools", "CRM/Helpdesk Platforms (Zendesk, Gorgias), Ticketing Systems, Case Documentation, SLA/KPI Management, User Training & Onboarding")
    ]
    
    for category, detail in skills:
        start_y = pdf.get_y()
        pdf.set_font("Helvetica", "B", 9.5)
        pdf.set_text_color(45, 55, 72)
        pdf.cell(50, 5, f"- {category}:")
        
        pdf.set_xy(68, start_y)
        pdf.set_font("Helvetica", "", 9.5)
        pdf.set_text_color(74, 85, 104)
        pdf.multi_cell(124, 5, detail, new_x="LMARGIN", new_y="NEXT")
        pdf.ln(1)
    
    # ------------------ RELEVANT EXPERIENCE ------------------
    add_section_header("Relevant Experience")
    
    # Job 1
    pdf.set_font("Helvetica", "B", 10.5)
    pdf.set_text_color(26, 54, 93)
    pdf.cell(120, 5, "Operations Customer Expert")
    pdf.set_font("Helvetica", "B", 9.5)
    pdf.set_text_color(74, 85, 104)
    pdf.cell(0, 5, "Feb 2026 - Present", align="R", new_x="LMARGIN", new_y="NEXT")
    
    pdf.set_font("Helvetica", "I", 9.5)
    pdf.set_text_color(74, 85, 104)
    pdf.cell(0, 5, "Teleperformance EPZ Majorel - Mombasa, Kenya (Remote/Hybrid)", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(1)
    
    pdf.set_font("Helvetica", "", 9.5)
    pdf.set_text_color(45, 55, 72)
    bullets_job1 = [
        "Diagnose and resolve 100+ inbound technical and application support tickets daily, ensuring compliance with strict SLA and performance KPIs.",
        "Troubleshoot and escalate complex software issues, achieving a 95% first-contact resolution rate and improving customer satisfaction scores.",
        "Document and track 200+ cases weekly in the company's ticketing/CRM platform, providing detailed technical logs to streamline developer investigation of system bugs.",
        "Trained and onboarded new team members on system functionality, remote helpdesk tools, and newly introduced software features."
    ]
    for b in bullets_job1:
        pdf.multi_cell(0, 5, f"- {b}", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(3)

    # Job 2
    pdf.set_font("Helvetica", "B", 10.5)
    pdf.set_text_color(26, 54, 93)
    pdf.cell(120, 5, "School Lead")
    pdf.set_font("Helvetica", "B", 9.5)
    pdf.set_text_color(74, 85, 104)
    pdf.cell(0, 5, "Oct 2025 - Jan 2026", align="R", new_x="LMARGIN", new_y="NEXT")
    
    pdf.set_font("Helvetica", "I", 9.5)
    pdf.set_text_color(74, 85, 104)
    pdf.cell(0, 5, "Bridge Talent; Food For Education - Mombasa, Kenya", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(1)
    
    pdf.set_font("Helvetica", "", 9.5)
    pdf.set_text_color(45, 55, 72)
    bullets_job2 = [
        "Managed system records and account updates for 500+ students and parents, ensuring database integrity and data accuracy.",
        "Troubleshot and resolved localized service and application delivery issues, reducing operational delays by 15% through proactive problem-solving.",
        "Addressed user inquiries with a 90% resolution rate within 24 hours, translating technical troubleshooting steps into clear instructions for non-technical users."
    ]
    for b in bullets_job2:
        pdf.multi_cell(0, 5, f"- {b}", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(3)

    # Job 3
    pdf.set_font("Helvetica", "B", 10.5)
    pdf.set_text_color(26, 54, 93)
    pdf.cell(120, 5, "Freelance Administrative & Operations Assistant")
    pdf.set_font("Helvetica", "B", 9.5)
    pdf.set_text_color(74, 85, 104)
    pdf.cell(0, 5, "Mar 2023 - Aug 2024", align="R", new_x="LMARGIN", new_y="NEXT")
    
    pdf.set_font("Helvetica", "I", 9.5)
    pdf.set_text_color(74, 85, 104)
    pdf.cell(0, 5, "AJNETWORKS", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(1)
    
    pdf.set_font("Helvetica", "", 9.5)
    pdf.set_text_color(45, 55, 72)
    bullets_job3 = [
        "Provided remote system and client support across 3 countries, resolving account access and platform-related queries via chat and email.",
        "Managed and audited database entry and record updates with a 99% accuracy rate, maintaining high data standards for reliable business intelligence.",
        "Coordinated technical documentation and tracking across 10+ parallel projects, ensuring timely delivery and minimal system downtime."
    ]
    for b in bullets_job3:
        pdf.multi_cell(0, 5, f"- {b}", new_x="LMARGIN", new_y="NEXT")
        
    # ------------------ EDUCATION ------------------
    add_section_header("Education")
    pdf.set_font("Helvetica", "B", 10.5)
    pdf.set_text_color(26, 54, 93)
    pdf.cell(120, 5, "Bachelor of Science in Mathematics and Computer Science")
    pdf.set_font("Helvetica", "", 9.5)
    pdf.set_text_color(74, 85, 104)
    pdf.cell(0, 5, "Technical University of Mombasa", align="R", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(1)
    pdf.set_font("Helvetica", "", 9.5)
    pdf.set_text_color(45, 55, 72)
    pdf.multi_cell(0, 5, "- Coursework in databases, systems, software engineering, and networking.", new_x="LMARGIN", new_y="NEXT")

    # ------------------ REFEREES ------------------
    add_section_header("Referees")
    referees = [
        "Caroline Mwania - Teleperformance | caroline.mwania@mj.teleperformance.com | 0116049712",
        "Jimmy Gitau - Bridge Talent Group | jimmy@bridgetalentgroup.com | +254 794 768683",
        "Abraham John - Freelance Remote | Ceo@ajnetworks.co | +254 793 329255"
    ]
    pdf.set_font("Helvetica", "", 9.5)
    pdf.set_text_color(45, 55, 72)
    for ref in referees:
        pdf.multi_cell(0, 5, f"- {ref}", new_x="LMARGIN", new_y="NEXT")

    # Output path
    pdf.output("Mary_Kinyanjui_Tailored_CV.pdf")
    print("PDF generated successfully!")

if __name__ == "__main__":
    create_resume()
