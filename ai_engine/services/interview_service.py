"""Mock interview question selection, answer evaluation, and skill roadmap generation."""

import re

from ai_engine.data.interview_questions import INTERVIEW_QUESTION_BANKS, DEFAULT_QUESTIONS


def get_mock_questions_for_role(role_name):
    for key in INTERVIEW_QUESTION_BANKS:
        if key.lower() in role_name.lower() or role_name.lower() in key.lower():
            return INTERVIEW_QUESTION_BANKS[key]
    return DEFAULT_QUESTIONS


def _keyword_matches(kw, text_lower):
    """Match a technical keyword or its common inflections on word boundaries."""
    kw_lower = kw.lower().strip()
    if re.search(r'\b' + re.escape(kw_lower) + r'\b', text_lower):
        return True
    if ' ' not in kw_lower and kw_lower.isalpha() and len(kw_lower) >= 4:
        if kw_lower.endswith('y'):
            stem = re.escape(kw_lower[:-1])
            return bool(re.search(r'\b' + stem + r'(y|ies|ied|ying)\b', text_lower))
        if kw_lower.endswith('e'):
            stem = re.escape(kw_lower[:-1])
            return bool(re.search(r'\b' + stem + r'(e|es|ed|ing|er|ation)\b', text_lower))
        return bool(re.search(r'\b' + re.escape(kw_lower) + r'(s|es|ed|ing|er)?\b', text_lower))
    return False


def evaluate_interview_answer(question_obj, user_answer):
    cleaned = (user_answer or "").strip()
    words = [w for w in re.findall(r'[a-zA-Z0-9_+#.-]+', cleaned) if any(c.isalnum() for c in w)]
    unique_chars = set(cleaned.lower().replace(' ', ''))

    if not cleaned or len(cleaned) < 5 or len(words) < 2 or len(unique_chars) < 3:
        return {
            'score': 0,
            'feedback': 'No meaningful answer provided. Please write a proper technical explanation with complete sentences and concepts.',
            'covered_keywords': [],
            'missed_concepts': question_obj.get('key_keywords', [])[:3]
        }

    answer_lower = cleaned.lower()
    non_answers = ("i don't know", "dont know", "do not know", "no idea", "not sure", "i forgot")
    if any(phrase in answer_lower for phrase in non_answers) and len(words) < 15:
        return {
            'score': 0,
            'feedback': 'No valid answer provided. Review the ideal interview answer below to learn the key concepts.',
            'covered_keywords': [],
            'missed_concepts': question_obj.get('key_keywords', [])[:3]
        }

    keywords = question_obj.get('key_keywords', [])
    matched_keywords = [kw for kw in keywords if _keyword_matches(kw, answer_lower)]
    missed_keywords = [kw for kw in keywords if kw not in matched_keywords]

    if not matched_keywords:
        return {
            'score': 0,
            'feedback': 'Incorrect or off-topic answer. None of the expected technical concepts were covered. Review the ideal answer outline below.',
            'covered_keywords': [],
            'missed_concepts': keywords[:3]
        }

    if len(cleaned) < 15 or len(words) < 4:
        return {
            'score': 10,
            'feedback': f"Partially relevant ({', '.join(matched_keywords)}), but far too brief. Elaborate with full technical details.",
            'covered_keywords': matched_keywords,
            'missed_concepts': missed_keywords[:3]
        }

    word_count = len(words)
    target_concepts = max(1, min(len(keywords), 5))
    keyword_score = min(75, int((len(matched_keywords) / target_concepts) * 75))
    accuracy_factor = min(1.0, len(matched_keywords) / 2)
    depth_score = int(min(25, (word_count / 35) * 25) * accuracy_factor)
    total_score = min(100, keyword_score + depth_score)

    if total_score >= 80:
        feedback = f"Outstanding answer! You effectively articulated key concepts ({', '.join(matched_keywords[:4])}) with good technical clarity."
    elif total_score >= 55:
        feedback = f"Good explanation touching on {', '.join(matched_keywords[:3])}. To make this answer stronger, consider addressing: {', '.join(missed_keywords[:3])}."
    else:
        feedback = f"Partially correct — you touched on {', '.join(matched_keywords[:2])}, but missed key depth. Include concepts such as: {', '.join(missed_keywords[:4])}."

    return {
        'score': total_score,
        'feedback': feedback,
        'covered_keywords': matched_keywords,
        'missed_concepts': missed_keywords[:3]
    }


def generate_skill_roadmap(missing_skills, role_name="Software Developer"):
    if not missing_skills:
        missing_skills = ['System Design', 'Docker & Containerization', 'Cloud Deployment (AWS/GCP)', 'Unit Testing & CI/CD']

    roadmap_steps = []
    weeks = [
        {"week": 1, "phase": "Foundational Mastery"},
        {"week": 2, "phase": "Core Implementation"},
        {"week": 3, "phase": "Integration & Projects"},
        {"week": 4, "phase": "Production Readiness & Deployment"}
    ]

    for idx, week_info in enumerate(weeks):
        skill = missing_skills[idx % len(missing_skills)].title()
        roadmap_steps.append({
            'week': week_info['week'],
            'phase': week_info['phase'],
            'skill': skill,
            'goal': f"Master fundamental principles, syntax, and common patterns of {skill}.",
            'project': f"Build a mini production-ready project incorporating {skill} into your existing portfolio.",
            'deliverable': "Deploy working code to GitHub with complete documentation and automated tests."
        })

    return roadmap_steps
