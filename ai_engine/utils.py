"""
Public facade for AI engine utilities.
Core implementations live under ai_engine.data and ai_engine.services.
"""

from ai_engine.data.skills import SKILL_CATEGORIES, ROLE_SKILLS
from ai_engine.data.interview_questions import INTERVIEW_QUESTION_BANKS, DEFAULT_QUESTIONS
from ai_engine.services.ats_analyzer import (
    extract_text_from_pdf,
    parse_contact_info,
    detect_sections,
    analyze_action_verbs_and_metrics,
    predict_role,
    analyze_resume,
    calculate_job_match,
)
from ai_engine.services.interview_service import (
    get_mock_questions_for_role,
    evaluate_interview_answer,
    generate_skill_roadmap,
)

__all__ = [
    'SKILL_CATEGORIES',
    'ROLE_SKILLS',
    'INTERVIEW_QUESTION_BANKS',
    'DEFAULT_QUESTIONS',
    'extract_text_from_pdf',
    'parse_contact_info',
    'detect_sections',
    'analyze_action_verbs_and_metrics',
    'predict_role',
    'analyze_resume',
    'calculate_job_match',
    'get_mock_questions_for_role',
    'evaluate_interview_answer',
    'generate_skill_roadmap',
]
