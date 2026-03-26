from fallback_analyzer import fallback_analysis

def analyze_resume(resume, job):
    """
    Cloud-compatible analyzer (NO LLaMA / Ollama)
    Uses fallback NLP-based analysis only.
    """

    try:
        result = fallback_analysis(resume, job)

        return {
            "mode": "fallback",
            "analysis": result,
            "improved_resume": generate_improved_resume(resume, result["missing_skills"])
        }

    except Exception as e:
        return {
            "mode": "error",
            "analysis": {"error": str(e)},
            "improved_resume": resume
        }


def generate_improved_resume(resume_text, missing_skills):
    """
    Simple rule-based resume improvement
    """

    improved_lines = []
    lines = resume_text.split("\n")

    for line in lines:
        line = line.strip()

        if not line:
            continue

        # Improve weak sentences
        if len(line) < 30 and line.lower().startswith(("worked", "did", "handled")):
            improved_lines.append(
                "• Developed and improved system performance using relevant technologies."
            )
        else:
            improved_lines.append(line)

    # Add missing skills section
    if missing_skills:
        improved_lines.append("\nSKILLS ADDED (Based on Job Description):")
        for skill in missing_skills[:10]:
            improved_lines.append(f"• {skill}")

    return "\n".join(improved_lines)