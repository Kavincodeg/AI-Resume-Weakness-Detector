WEAKNESS_PROMPT = """
You are an expert technical recruiter and resume reviewer.

Task:
1. Identify weak or vague points in the resume
2. Identify missing skills based on the job description
3. Suggest clear improvements with better wording

Resume:
{resume}

Job Description:
{job}

Return the answer in clear bullet points.
"""
