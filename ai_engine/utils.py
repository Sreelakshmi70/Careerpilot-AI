import pdfplumber

SKILL_CATEGORIES = {
    'software': ['python', 'java', 'django', 'spring boot', 'react', 'javascript'],
    'database': ['mysql', 'postgresql', 'mongodb'],
    'cloud': ['aws', 'azure', 'docker'],

    'design': ['figma', 'photoshop', 'illustrator', 'ui/ux'],

    'finance': ['tally', 'gst', 'excel', 'accounting', 'bookkeeping'],

    'marketing': ['seo', 'google ads', 'social media', 'content marketing'],

    'healthcare': ['patient care', 'pharmacy', 'clinical', 'nursing'],

    'education': ['teaching', 'curriculum', 'classroom management', 'lesson planning'],

    'hr': ['recruitment', 'payroll', 'employee relations', 'onboarding'],

    'administration': ['office administration', 'data entry', 'ms office', 'communication'],

    'engineering': ['autocad', 'solidworks', 'mechanical', 'civil engineering'],
}

ROLE_SKILLS = {
    'Python Developer': ['python', 'django', 'flask', 'fastapi', 'rest api', 'docker', 'aws'],
    'Java Developer': ['java', 'spring boot', 'hibernate', 'docker', 'aws'],
    'Frontend Developer': ['react', 'javascript', 'html', 'css', 'bootstrap'],
    'UI/UX Designer': ['figma', 'ui/ux', 'photoshop', 'illustrator'],
    'Accountant': ['tally', 'gst', 'excel', 'accounting', 'bookkeeping'],
    'Teacher': ['teaching', 'lesson planning', 'classroom management'],
    'HR Executive': ['recruitment', 'payroll', 'onboarding'],
    'Digital Marketing Executive': ['seo', 'google ads', 'social media', 'content marketing'],
    'Nurse': ['nursing', 'patient care', 'clinical'],
    'Civil Engineer': ['autocad', 'civil engineering'],
    'Mechanical Engineer': ['solidworks', 'mechanical'],
    'Office Administrator': ['office administration', 'data entry', 'ms office', 'communication'],
}
def predict_role(text):
    text = text.lower()
    scores = {}

    for role, skills in ROLE_SKILLS.items():
        matched = [skill for skill in skills if skill in text]
        scores[role] = len(matched)

    best_role = max(scores, key=scores.get)

    if scores[best_role] == 0:
        return 'General Professional', scores

    return best_role, scores
def analyze_resume(pdf_path):
    text = ''

    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            text += page.extract_text() or ''

    text = text.lower()

    role, role_scores = predict_role(text)

    expected_skills = ROLE_SKILLS.get(role, [])

    matched = [skill for skill in expected_skills if skill in text]
    missing = [skill for skill in expected_skills if skill not in text]

    score = int((len(matched) / len(expected_skills)) * 100) if expected_skills else 0

    return {
        'score': score,
        'matched': matched,
        'missing': missing[:5],
        'role': role,
        'role_scores': role_scores,
    }