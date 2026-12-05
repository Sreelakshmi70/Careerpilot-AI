"""PDF parsing, ATS resume scoring, role prediction, and job-match services."""

import re
import pdfplumber

from ai_engine.data.skills import ROLE_SKILLS


def extract_text_from_pdf(pdf_path):
    text = ''
    try:
        with pdfplumber.open(pdf_path) as pdf:
            for page in pdf.pages:
                extracted = page.extract_text()
                if extracted:
                    text += extracted + '\n'
    except Exception as e:
        print(f"Error extracting text from PDF: {e}")
    return text


def parse_contact_info(text):
    info = {
        'email': None,
        'phone': None,
        'linkedin': False,
        'github': False,
        'score': 0
    }
    email_match = re.search(r'[\w\.-]+@[\w\.-]+\.\w+', text)
    if email_match:
        info['email'] = email_match.group(0)
        info['score'] += 3

    phone_match = re.search(r'(\+?\d{1,3}[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}', text)
    if phone_match:
        info['phone'] = phone_match.group(0)
        info['score'] += 3

    if 'linkedin.com' in text.lower():
        info['linkedin'] = True
        info['score'] += 2

    if 'github.com' in text.lower() or 'gitlab.com' in text.lower():
        info['github'] = True
        info['score'] += 2

    return info


def detect_sections(text):
    text_lower = text.lower()
    sections = {
        'education': any(k in text_lower for k in ['education', 'academics', 'bachelor', 'master', 'b.tech', 'degree', 'university', 'college']),
        'experience': any(k in text_lower for k in ['experience', 'employment', 'work history', 'internship', 'professional experience']),
        'projects': any(k in text_lower for k in ['project', 'projects', 'key projects', 'academic projects']),
        'skills': any(k in text_lower for k in ['skills', 'technical skills', 'core competencies', 'technologies', 'proficiencies']),
        'certifications': any(k in text_lower for k in ['certification', 'certificates', 'achievements', 'courses', 'licenses'])
    }
    score = sum(4 for found in sections.values() if found)
    return sections, score


def analyze_action_verbs_and_metrics(text):
    text_lower = text.lower()
    action_verbs = [
        'developed', 'designed', 'implemented', 'created', 'managed', 'led',
        'optimized', 'architected', 'built', 'automated', 'configured',
        'reduced', 'increased', 'delivered', 'deployed', 'launched',
        'executed', 'resolved', 'analyzed', 'collaborated', 'maintained'
    ]
    found_verbs = [verb for verb in action_verbs if re.search(r'\b' + verb + r'\b', text_lower)]

    metrics = re.findall(r'(\d+%\s*|\$\d+|\d+\+|\b\d+\s*(?:users|clients|projects|ms|seconds|times)\b)', text_lower)

    verb_score = min(15, len(found_verbs) * 3)
    metric_score = min(10, len(metrics) * 3)
    total_impact_score = verb_score + metric_score

    return {
        'found_verbs': found_verbs,
        'metrics_count': len(metrics),
        'score': total_impact_score
    }


def predict_role(text):
    text_lower = text.lower()
    scores = {}

    for role, skills in ROLE_SKILLS.items():
        matched = [skill for skill in skills if re.search(r'\b' + re.escape(skill) + r'\b', text_lower)]
        scores[role] = len(matched)

    sorted_roles = sorted(scores.items(), key=lambda item: item[1], reverse=True)
    best_role, top_score = sorted_roles[0]

    if top_score == 0:
        return 'General Professional', scores

    return best_role, scores


def analyze_resume(pdf_path):
    text = extract_text_from_pdf(pdf_path)
    if not text.strip():
        return {
            'score': 10,
            'role': 'Undetermined',
            'matched': [],
            'missing': [],
            'strengths': ['PDF file detected'],
            'weaknesses': ['The uploaded PDF contains no extractable text or is a scanned image.'],
            'recommendations': 'Ensure your resume is text-selectable and not a scanned picture or image.',
            'role_scores': {},
            'breakdown': {'sections': 0, 'contact': 0, 'skills': 0, 'impact': 0}
        }

    text_lower = text.lower()

    contact_info = parse_contact_info(text)
    contact_score = contact_info['score']

    sections, section_score = detect_sections(text)

    impact_data = analyze_action_verbs_and_metrics(text)
    impact_score = impact_data['score']

    role, role_scores = predict_role(text)
    expected_skills = ROLE_SKILLS.get(role, [])

    matched = [skill for skill in expected_skills if re.search(r'\b' + re.escape(skill) + r'\b', text_lower)]
    missing = [skill for skill in expected_skills if skill not in matched]

    if expected_skills:
        skill_ratio = len(matched) / len(expected_skills)
        skill_score = int(skill_ratio * 45)
    else:
        skill_score = 15

    total_ats_score = min(100, contact_score + section_score + impact_score + skill_score)

    strengths = []
    if sections['skills']:
        strengths.append(f"Strong technical skill alignment for {role}")
    if sections['projects']:
        strengths.append("Dedicated projects section highlighting practical experience")
    if impact_data['found_verbs']:
        strengths.append(f"Effective use of professional action verbs ({', '.join(impact_data['found_verbs'][:4])})")
    if contact_info['linkedin'] or contact_info['github']:
        strengths.append("Online presence verified (LinkedIn/GitHub profiles included)")
    if len(strengths) == 0:
        strengths.append("Resume contains core professional terminology")

    weaknesses = []
    missing_sections = [sec.capitalize() for sec, found in sections.items() if not found]
    if missing_sections:
        weaknesses.append(f"Missing recommended standard sections: {', '.join(missing_sections)}")
    if impact_data['metrics_count'] == 0:
        weaknesses.append("Lack of quantifiable metrics (e.g., %, numbers, measurable project impact)")
    if not contact_info['linkedin'] or not contact_info['github']:
        weaknesses.append("Missing professional online links (LinkedIn profile or GitHub repository)")
    if len(missing) > 3:
        weaknesses.append(f"Missing several in-demand skills for {role} ({', '.join(missing[:4])})")
    if len(weaknesses) == 0:
        weaknesses.append("No critical formatting flaws detected; consider minor polish.")

    recs = []
    if missing:
        recs.append(f"Boost your technical credibility by gaining and listing skills like {', '.join(missing[:4])}.")
    if impact_data['metrics_count'] == 0:
        recs.append("Incorporate quantifiable metrics in your project bullet points (e.g., 'Enhanced query latency by 25%').")
    if not contact_info['github']:
        recs.append("Add a GitHub profile link with relevant repositories to validate hands-on code quality.")
    if not recs:
        recs.append("Maintain an up-to-date portfolio and tailor your resume summary to specific job descriptions.")

    return {
        'score': total_ats_score,
        'role': role,
        'role_scores': role_scores,
        'matched': matched,
        'missing': missing[:6],
        'strengths': strengths,
        'weaknesses': weaknesses,
        'recommendations': " ".join(recs),
        'breakdown': {
            'sections': section_score,
            'contact': contact_score,
            'skills': skill_score,
            'impact': impact_score
        }
    }


def calculate_job_match(pdf_path, job_title, job_skills_text, job_description=""):
    text = extract_text_from_pdf(pdf_path)
    if not text.strip():
        return {
            'match_score': 0,
            'matched_skills': [],
            'missing_skills': [],
            'ai_summary': 'No readable text extracted from applicant resume.'
        }

    text_lower = text.lower()

    raw_skills = re.split(r'[,/\n;]+', job_skills_text or "")
    required_skills = [s.strip().lower() for s in raw_skills if len(s.strip()) > 1]

    if not required_skills:
        for role, skills in ROLE_SKILLS.items():
            if role.lower() in job_title.lower() or job_title.lower() in role.lower():
                required_skills = skills[:8]
                break

    matched = []
    missing = []
    for skill in required_skills:
        if re.search(r'\b' + re.escape(skill) + r'\b', text_lower):
            matched.append(skill)
        else:
            missing.append(skill)

    if required_skills:
        skill_score = int((len(matched) / len(required_skills)) * 70)
    else:
        skill_score = 40

    title_words = [w for w in re.split(r'\W+', job_title.lower()) if len(w) > 3]
    title_matches = sum(1 for w in title_words if w in text_lower)
    title_score = min(15, title_matches * 5)

    sections, sec_score = detect_sections(text)
    profile_quality = int((sec_score / 20) * 15)

    final_match_score = min(100, skill_score + title_score + profile_quality)

    if final_match_score >= 80:
        summary = f"Strong Candidate! Matches {len(matched)} of {len(required_skills)} required skills ({', '.join(matched[:3])}). Excellent fit for {job_title}."
    elif final_match_score >= 50:
        summary = f"Potential Fit. Demonstrates proficiency in {', '.join(matched[:3]) or 'core areas'}, but lacks {', '.join(missing[:3]) or 'certain specific requirements'}."
    else:
        summary = f"Low Fit for {job_title}. Missing key prerequisites ({', '.join(missing[:4])})."

    return {
        'match_score': final_match_score,
        'matched_skills': matched,
        'missing_skills': missing,
        'ai_summary': summary
    }
