from langchain_core.tools import tool


# ============================================================
# SGPA CALCULATOR
# ============================================================

@tool
def calculate_sgpa(subjects: list[dict]) -> float:
    """
    Calculate SGPA using subject credits and grade points.
    """

    if not subjects:
        raise ValueError("At least one subject is required.")

    total_credits = 0
    weighted_points = 0

    for subject in subjects:

        credits = subject["credits"]
        grade_point = subject["grade_point"]

        if credits <= 0:
            raise ValueError("Credits must be greater than zero.")

        if grade_point < 0:
            raise ValueError("Grade point cannot be negative.")

        total_credits += credits
        weighted_points += credits * grade_point

    return round(weighted_points / total_credits, 2)


# ============================================================
# CGPA CALCULATOR
# ============================================================

@tool
def calculate_cgpa(semester_results: list[dict]) -> float:
    """
    Calculate CGPA using semester SGPA values and credits.
    """

    if not semester_results:
        raise ValueError("At least one semester is required.")

    total_credits = 0
    weighted_sgpa = 0

    for semester in semester_results:

        sgpa = semester["sgpa"]
        credits = semester["credits"]

        if credits <= 0:
            raise ValueError("Semester credits must be greater than zero.")

        if sgpa < 0:
            raise ValueError("SGPA cannot be negative.")

        total_credits += credits
        weighted_sgpa += sgpa * credits

    return round(weighted_sgpa / total_credits, 2)


# ============================================================
# VTU KNOWLEDGE TOOL
# ============================================================

@tool
def vtu_information(query: str) -> str:
    """
    Provide important official VTU information.

    This tool contains curated information from official VTU
    notifications and documents.
    """

    return """
VTU OFFICIAL INFORMATION

1. VTU 2026-27 FIRST SEMESTER — UG PROGRAMMES

Applicable to:
B.E./B.Tech., B.Arch, B.Des, B.Plan, B.Sc., BBA and BCA.

Commencement of Semester, Skill & SIP, Orientation:
August 3, 2026

Commencement of Classes:
August 17, 2026

Last Working Day:
December 19, 2026

Theory Examinations:
December 21, 2026 to January 18, 2027

Practical/Viva Examinations:
January 20, 2027 to February 5, 2027

Commencement of Next Semester:
February 8, 2027

Official source:
https://vtu.ac.in/


2. VTU 2026-27 FIFTH SEMESTER — UG PROGRAMMES

Commencement of Classes:
September 7, 2026

Last Working Day:
December 30, 2026

Theory Examinations:
January 4, 2027 to February 5, 2027

Practical/Viva Examinations:
February 8, 2027 to February 20, 2027

Commencement of Next Semester:
February 22, 2027

Official source:
https://vtu.ac.in/


3. VTU 2026-27 THIRD SEMESTER — PG PROGRAMMES

For M.Tech/M.Arch/M.Plan/MCA/M.Sc.:

Commencement of Classes:
August 17, 2026

Last Working Day:
December 7, 2026

Theory Examinations:
December 10, 2026 to January 7, 2027

Practical/Viva Examinations:
January 9, 2027 to January 14, 2027

Next Semester:
January 18, 2027

Official source:
https://vtu.ac.in/


IMPORTANT:

The academic calendars are tentative and may be modified by VTU.

For the latest official notifications, students should verify:
https://vtu.ac.in/

If the requested information is not available in this knowledge base,
tell the student that they should check the official VTU website.
"""