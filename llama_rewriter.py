from ollama_client import run_llama3

def rewrite_with_llama(resume_text, job_text):
    prompt = f"""
You are a professional technical recruiter.

Task:
Rewrite the following resume to better match the given job description.
- Keep facts truthful
- Improve clarity and impact
- Use professional bullet points
- Do NOT add fake experience
- Optimize for ATS

Job Description:
{job_text}

Resume:
{resume_text}

Return ONLY the improved resume text.
"""

    return run_llama3(prompt)
