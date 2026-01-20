from ollama_client import run_llama3
from fallback_analyzer import fallback_analysis
from llama_rewriter import rewrite_with_llama
from prompts import WEAKNESS_PROMPT

def analyze_resume(resume, job):
    try:
        analysis_prompt = WEAKNESS_PROMPT.format(resume=resume, job=job)
        analysis = run_llama3(analysis_prompt)

        improved_resume = rewrite_with_llama(resume, job)

        return {
            "mode": "llama3",
            "analysis": analysis,
            "improved_resume": improved_resume
        }

    except Exception:
        fallback = fallback_analysis(resume, job)
        return {
            "mode": "fallback",
            "analysis": fallback,
            "improved_resume": resume
        }
