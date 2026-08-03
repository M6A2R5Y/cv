# Mary Kinyanjui - Tailored CV

This repository contains the tailored CV and resources for Mary Kinyanjui, optimized for the **Junior Full-Stack Support Engineer** role.

## Contents

* **[Mary_Kinyanjui_Tailored_CV.pdf](Mary_Kinyanjui_Tailored_CV.pdf):** The final, professionally formatted PDF version of the resume.
* **[Mary_Kinyanjui_Tailored_CV.md](Mary_Kinyanjui_Tailored_CV.md):** The markdown source file of the tailored resume content.
* **[generate_pdf.py](generate_pdf.py):** The custom Python script used to compile the markdown content into the styled PDF using `fpdf2`.
* **[requirements.txt](requirements.txt):** Python dependencies required to run the PDF generator.

---

## How to Generate/Modify the PDF

If you want to edit the resume content and recompile the PDF, you can run the generator script:

1. Create and activate a Python virtual environment:
   ```bash
   python -m venv .venv
   # On Windows:
   .\.venv\Scripts\activate
   # On macOS/Linux:
   source .venv/bin/activate
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the generator script:
   ```bash
   python generate_pdf.py
   ```
