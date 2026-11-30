import os
import re
import pdfplumber
from django.conf import settings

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

    # =========================
    # SOFTWARE / IT
    # =========================

    'Python Developer': [
        'python','django','flask','fastapi','rest api','mysql',
        'postgresql','sqlite','git','github','docker','linux',
        'html','css','javascript'
    ],

    'Java Developer': [
        'java','spring boot','hibernate','jdbc','maven',
        'mysql','git','oops'
    ],

    'C# Developer': [
        'c#','.net','asp.net','sql server','visual studio'
    ],

    '.NET Developer': [
        '.net','asp.net','c#','sql server','mvc'
    ],

    'PHP Developer': [
        'php','laravel','codeigniter','mysql'
    ],

    'Frontend Developer': [
        'html','css','javascript','bootstrap',
        'react','angular','vue','jquery'
    ],

    'Backend Developer': [
        'python','django','flask','fastapi',
        'mysql','postgresql','rest api'
    ],

    'Full Stack Developer': [
        'python','django','javascript',
        'react','mysql','html','css'
    ],

    'Software Engineer': [
        'programming','algorithms','git',
        'database','problem solving'
    ],

    'Web Developer': [
        'html','css','javascript',
        'bootstrap','django'
    ],

    'React Developer': [
        'react','javascript','redux',
        'html','css'
    ],

    'Angular Developer': [
        'angular','typescript',
        'html','css'
    ],

    'Vue Developer': [
        'vue','javascript','html','css'
    ],

    'Node.js Developer': [
        'node.js','express','mongodb',
        'javascript','api'
    ],

    'Flutter Developer': [
        'flutter','dart','firebase','api'
    ],

    'Android Developer': [
        'java','kotlin',
        'android studio','firebase'
    ],

    'iOS Developer': [
        'swift','ios','xcode'
    ],

    'Software Tester': [
        'manual testing','selenium',
        'jira','test cases'
    ],

    'QA Engineer': [
        'selenium','automation',
        'testing','jira'
    ],

    'DevOps Engineer': [
        'docker','kubernetes',
        'jenkins','aws','linux'
    ],

    'Cloud Engineer': [
        'aws','azure','gcp',
        'docker','terraform'
    ],

    'Cyber Security Analyst': [
        'ethical hacking',
        'network security',
        'linux',
        'penetration testing'
    ],

    'Network Engineer': [
        'networking',
        'ccna',
        'routing',
        'switching'
    ],

    'System Administrator': [
        'linux',
        'windows server',
        'networking'
    ],

    'Database Administrator': [
        'mysql',
        'postgresql',
        'oracle',
        'sql server'
    ],

    # =========================
    # AI / DATA
    # =========================

    'AI Engineer': [
        'python',
        'tensorflow',
        'machine learning',
        'deep learning',
        'pytorch'
    ],

    'Machine Learning Engineer': [
        'python',
        'machine learning',
        'tensorflow',
        'pandas',
        'numpy'
    ],

    'Data Scientist': [
        'python',
        'machine learning',
        'pandas',
        'numpy',
        'statistics'
    ],

    'Data Analyst': [
        'excel',
        'sql',
        'power bi',
        'tableau',
        'python'
    ],

    'Business Analyst': [
        'excel',
        'sql',
        'communication',
        'documentation'
    ],

    # =========================
    # DESIGN
    # =========================

    'UI/UX Designer': [
        'figma',
        'ui/ux',
        'wireframe',
        'prototype'
    ],

    'Graphic Designer': [
        'photoshop',
        'illustrator',
        'coreldraw',
        'figma'
    ],

    'Web Designer': [
        'html',
        'css',
        'figma',
        'bootstrap'
    ],

    'Product Designer': [
        'figma',
        'prototype',
        'wireframe'
    ],

    'Interior Designer': [
        'autocad',
        '3d max',
        'sketchup'
    ],

    'Fashion Designer': [
        'fashion',
        'illustration',
        'textile'
    ],
        # =========================
    # SALES & BUSINESS DEVELOPMENT
    # =========================

    'Sales Executive': [
        'sales','communication','negotiation',
        'customer relationship','lead generation'
    ],

    'Senior Sales Executive': [
        'sales','lead generation',
        'client relationship','negotiation'
    ],

    'Sales Manager': [
        'sales','team management',
        'crm','business development',
        'lead generation'
    ],

    'Area Sales Manager': [
        'sales','territory management',
        'crm','team management'
    ],

    'Regional Sales Manager': [
        'sales','business development',
        'team management','crm'
    ],

    'Business Development Executive': [
        'business development',
        'sales',
        'lead generation',
        'client relationship',
        'communication',
        'negotiation',
        'crm',
        'marketing',
        'cold calling',
        'presentation'
    ],

    'Business Development Manager': [
        'business development',
        'sales management',
        'team management',
        'lead generation',
        'market research',
        'crm',
        'revenue growth',
        'negotiation'
    ],

    'Relationship Manager': [
        'client relationship',
        'crm',
        'sales',
        'communication'
    ],

    'Account Manager': [
        'client relationship',
        'sales',
        'crm',
        'negotiation'
    ],

    'Inside Sales Executive': [
        'inside sales',
        'cold calling',
        'lead generation',
        'crm'
    ],

    'Telecaller': [
        'communication',
        'sales',
        'cold calling'
    ],

    # =========================
    # MARKETING
    # =========================

    'Marketing Executive': [
        'marketing',
        'branding',
        'campaign',
        'market research'
    ],

    'Marketing Manager': [
        'marketing',
        'branding',
        'leadership',
        'campaign'
    ],

    'Digital Marketing Executive': [
        'seo',
        'google ads',
        'social media',
        'content marketing',
        'email marketing'
    ],

    'SEO Specialist': [
        'seo',
        'google analytics',
        'keyword research'
    ],

    'SEM Specialist': [
        'google ads',
        'ppc',
        'sem'
    ],

    'Social Media Manager': [
        'social media',
        'facebook',
        'instagram',
        'linkedin',
        'content'
    ],

    'Content Writer': [
        'content writing',
        'copywriting',
        'seo',
        'blogging'
    ],

    'Copywriter': [
        'copywriting',
        'creative writing',
        'seo'
    ],

    'Email Marketing Specialist': [
        'email marketing',
        'mailchimp',
        'campaign'
    ],

    'Brand Manager': [
        'branding',
        'marketing',
        'campaign'
    ],

    # =========================
    # HR
    # =========================

    'HR Executive': [
        'recruitment',
        'payroll',
        'onboarding',
        'employee relations'
    ],

    'HR Manager': [
        'recruitment',
        'training',
        'employee engagement',
        'payroll'
    ],

    'Technical Recruiter': [
        'recruitment',
        'technical hiring',
        'interview'
    ],

    'Talent Acquisition Specialist': [
        'talent acquisition',
        'recruitment',
        'sourcing'
    ],

    'HR Generalist': [
        'recruitment',
        'payroll',
        'hr operations'
    ],

    # =========================
    # FINANCE & BANKING
    # =========================

    'Accountant': [
        'tally',
        'gst',
        'accounting',
        'bookkeeping',
        'excel'
    ],

    'Senior Accountant': [
        'accounting',
        'gst',
        'taxation',
        'tally'
    ],

    'Financial Analyst': [
        'excel',
        'financial analysis',
        'budgeting',
        'forecasting'
    ],

    'Auditor': [
        'auditing',
        'gst',
        'taxation',
        'accounting'
    ],

    'Tax Consultant': [
        'gst',
        'income tax',
        'taxation'
    ],

    'Finance Manager': [
        'budgeting',
        'forecasting',
        'finance'
    ],

    'Bank Officer': [
        'banking',
        'loan processing',
        'customer service'
    ],

    'Loan Officer': [
        'loan',
        'banking',
        'documentation'
    ],

    'Credit Analyst': [
        'credit analysis',
        'finance',
        'banking'
    ],

    'Relationship Officer': [
        'customer relationship',
        'banking',
        'sales'
    ],    # =========================
    # EDUCATION
    # =========================

    'Teacher': [
        'teaching', 'lesson planning', 'curriculum', 'classroom management'
    ],

    'Assistant Professor': [
        'teaching', 'research', 'curriculum', 'presentation'
    ],

    'Professor': [
        'teaching', 'research', 'publication'
    ],

    'Lecturer': [
        'teaching', 'communication', 'presentation'
    ],

    'Trainer': [
        'training', 'presentation', 'communication'
    ],

    'Tutor': [
        'teaching', 'subject knowledge'
    ],

    'Academic Coordinator': [
        'curriculum', 'administration', 'communication'
    ],

    # =========================
    # HEALTHCARE
    # =========================

    'Doctor': [
        'diagnosis', 'patient care', 'medical'
    ],

    'Nurse': [
        'nursing', 'patient care', 'clinical'
    ],

    'Pharmacist': [
        'pharmacy', 'medicine', 'inventory'
    ],

    'Medical Lab Technician': [
        'laboratory', 'sample testing', 'clinical'
    ],

    'Physiotherapist': [
        'physiotherapy', 'rehabilitation', 'patient care'
    ],

    'Dentist': [
        'dentistry', 'patient care'
    ],

    'Radiographer': [
        'radiology', 'xray', 'ct scan'
    ],

    'Hospital Administrator': [
        'hospital management', 'administration'
    ],

    # =========================
    # ENGINEERING
    # =========================

    'Civil Engineer': [
        'autocad', 'civil engineering', 'site supervision'
    ],

    'Mechanical Engineer': [
        'solidworks', 'autocad', 'manufacturing'
    ],

    'Electrical Engineer': [
        'electrical', 'plc', 'maintenance'
    ],

    'Electronics Engineer': [
        'embedded systems', 'pcb', 'microcontroller'
    ],

    'Site Engineer': [
        'site supervision', 'construction', 'autocad'
    ],

    'Project Engineer': [
        'project management', 'planning', 'autocad'
    ],

    'Production Engineer': [
        'production', 'manufacturing', 'quality control'
    ],

    'Quality Engineer': [
        'quality assurance', 'quality control', 'iso'
    ],

    'Maintenance Engineer': [
        'maintenance', 'mechanical', 'electrical'
    ],

    'Architect': [
        'autocad', 'revit', 'architecture'
    ],

    'Quantity Surveyor': [
        'estimation', 'quantity surveying', 'autocad'
    ],

    # =========================
    # MANUFACTURING
    # =========================

    'Machine Operator': [
        'machine operation', 'maintenance'
    ],

    'CNC Operator': [
        'cnc', 'machine operation'
    ],

    'Production Supervisor': [
        'production', 'team management'
    ],

    'Plant Manager': [
        'plant management', 'production'
    ],

    'Quality Inspector': [
        'inspection', 'quality control'
    ],

    # =========================
    # LOGISTICS
    # =========================

    'Logistics Executive': [
        'warehouse', 'inventory', 'supply chain'
    ],

    'Warehouse Executive': [
        'warehouse', 'inventory'
    ],

    'Warehouse Manager': [
        'warehouse', 'team management'
    ],

    'Supply Chain Executive': [
        'supply chain', 'procurement', 'inventory'
    ],

    'Procurement Executive': [
        'procurement', 'vendor management'
    ],

    'Purchase Executive': [
        'purchase', 'vendor management'
    ],

    'Inventory Controller': [
        'inventory', 'stock management'
    ],

    # =========================
    # HOSPITALITY
    # =========================

    'Hotel Manager': [
        'hotel management', 'customer service'
    ],

    'Receptionist': [
        'communication', 'customer service', 'ms office'
    ],

    'Front Office Executive': [
        'customer service', 'front office'
    ],

    'Chef': [
        'cooking', 'food preparation'
    ],

    'Restaurant Manager': [
        'restaurant management', 'customer service'
    ],

    'Housekeeping Executive': [
        'housekeeping', 'cleaning'
    ],

    # =========================
    # AVIATION
    # =========================

    'Cabin Crew': [
        'customer service', 'aviation', 'communication'
    ],

    'Airport Ground Staff': [
        'airport operations', 'customer service'
    ],

    'Flight Dispatcher': [
        'aviation', 'flight planning'
    ],

    # =========================
    # MEDIA & CREATIVE
    # =========================

    'Journalist': [
        'news writing', 'reporting', 'editing'
    ],

    'News Anchor': [
        'presentation', 'communication'
    ],

    'Video Editor': [
        'premiere pro', 'after effects'
    ],

    'Photographer': [
        'photography', 'lightroom', 'photoshop'
    ],

    'Animator': [
        'animation', 'blender', 'maya'
    ],

    'Motion Graphics Designer': [
        'after effects', 'animation'
    ],

    # =========================
    # RETAIL
    # =========================

    'Retail Sales Associate': [
        'sales', 'customer service'
    ],

    'Store Manager': [
        'inventory', 'sales', 'team management'
    ],

    'Cashier': [
        'billing', 'cash handling'
    ],

    # =========================
    # LEGAL
    # =========================

    'Lawyer': [
        'legal research', 'litigation', 'contract'
    ],

    'Legal Advisor': [
        'legal drafting', 'contract'
    ],

    'Legal Assistant': [
        'documentation', 'legal research'
    ],

    # =========================
    # AGRICULTURE
    # =========================

    'Agricultural Officer': [
        'agriculture', 'crop management', 'soil testing'
    ],

    'Farm Manager': [
        'farming', 'crop management'
    ],

    # =========================
    # BEAUTY & WELLNESS
    # =========================

    'Beautician': [
        'beauty', 'makeup', 'hair styling'
    ],

    'Hair Stylist': [
        'hair cutting', 'hair styling'
    ],

    'Makeup Artist': [
        'makeup', 'beauty'
    ],

    'Fitness Trainer': [
        'fitness', 'nutrition', 'training'
    ],

    'Yoga Instructor': [
        'yoga', 'fitness', 'meditation'
    ],

    # =========================
    # GOVERNMENT
    # =========================

    'Administrative Officer': [
        'administration', 'documentation', 'communication'
    ],

    'Clerk': [
        'documentation', 'typing', 'ms office'
    ],

    'Police Officer': [
        'law enforcement', 'investigation'
    ],

    'Fire Officer': [
        'fire safety', 'emergency response'
    ]
}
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
    # Email Regex
    email_match = re.search(r'[\w\.-]+@[\w\.-]+\.\w+', text)
    if email_match:
        info['email'] = email_match.group(0)
        info['score'] += 3

    # Phone Regex
    phone_match = re.search(r'(\+?\d{1,3}[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}', text)
    if phone_match:
        info['phone'] = phone_match.group(0)
        info['score'] += 3

    # LinkedIn
    if 'linkedin.com' in text.lower():
        info['linkedin'] = True
        info['score'] += 2

    # GitHub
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
    # Section score out of 20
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

    # Metrics regex (% or numbers with users/k/m/seconds)
    metrics = re.findall(r'(\d+%\s*|\$\d+|\d+\+|\b\d+\s*(?:users|clients|projects|ms|seconds|times)\b)', text_lower)

    # Score calculation (max 25 pts)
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

    # 1. Contact Info (Max 10 pts)
    contact_info = parse_contact_info(text)
    contact_score = contact_info['score']

    # 2. Section Checks (Max 20 pts)
    sections, section_score = detect_sections(text)

    # 3. Action Verbs & Metrics (Max 25 pts)
    impact_data = analyze_action_verbs_and_metrics(text)
    impact_score = impact_data['score']

    # 4. Role Prediction & Skill Matching (Max 45 pts)
    role, role_scores = predict_role(text)
    expected_skills = ROLE_SKILLS.get(role, [])

    matched = [skill for skill in expected_skills if re.search(r'\b' + re.escape(skill) + r'\b', text_lower)]
    missing = [skill for skill in expected_skills if skill not in matched]

    if expected_skills:
        skill_ratio = len(matched) / len(expected_skills)
        skill_score = int(skill_ratio * 45)
    else:
        skill_score = 15

    # Total ATS Score (0 - 100)
    total_ats_score = min(100, contact_score + section_score + impact_score + skill_score)

    # Strengths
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

    # Weaknesses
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

    # Recommendations
    recs = []
    if missing:
        recs.append(f"Boost your technical credibility by gaining and listing skills like {', '.join(missing[:4])}.")
    if impact_data['metrics_count'] == 0:
        recs.append("Incorporate quantifiable metrics in your project bullet points (e.g., 'Enhanced query latency by 25%').")
    if not contact_info['github']:
        recs.append("Add a GitHub profile link with relevant repositories to validate hands-on code quality.")
    if not recs:
        recs.append("Maintain an up-to-date portfolio and tailor your resume summary to specific job descriptions.")

    recommendations_text = " ".join(recs)

    return {
        'score': total_ats_score,
        'role': role,
        'role_scores': role_scores,
        'matched': matched,
        'missing': missing[:6],
        'strengths': strengths,
        'weaknesses': weaknesses,
        'recommendations': recommendations_text,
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

    # Parse job skills (split by comma, newline, or slash)
    raw_skills = re.split(r'[,/\n;]+', job_skills_text or "")
    required_skills = [s.strip().lower() for s in raw_skills if len(s.strip()) > 1]

    # If no explicit skills provided in job, look for skills from ROLE_SKILLS matching job_title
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

    # Calculate skill match score (max 70 pts)
    if required_skills:
        skill_score = int((len(matched) / len(required_skills)) * 70)
    else:
        skill_score = 40

    # Title relevance (max 15 pts)
    title_words = [w for w in re.split(r'\W+', job_title.lower()) if len(w) > 3]
    title_matches = sum(1 for w in title_words if w in text_lower)
    title_score = min(15, title_matches * 5)

    # General profile quality (max 15 pts)
    sections, sec_score = detect_sections(text)
    profile_quality = int((sec_score / 20) * 15)

    final_match_score = min(100, skill_score + title_score + profile_quality)

    # AI Summary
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


INTERVIEW_QUESTION_BANKS = {
    'Python Developer': [
        {
            'id': 'q1',
            'question': 'How does Django ORM handle lazy evaluation, and what is the difference between select_related and prefetch_related?',
            'category': 'Backend Architecture',
            'key_keywords': ['query', 'database', 'join', 'foreign key', 'cache', 'lazy', 'performance'],
            'ideal_answer': 'Querysets in Django are lazy; they hit the DB only when evaluated. select_related performs a SQL JOIN for single-valued relationships (ForeignKey, OneToOne), while prefetch_related does a separate query and in-memory join for multi-valued relationships (ManyToMany, reverse ForeignKey).'
        },
        {
            'id': 'q2',
            'question': 'How do you design a secure, scalable RESTful API with Django REST Framework (DRF)?',
            'category': 'API Design & Security',
            'key_keywords': ['authentication', 'permission', 'jwt', 'throttle', 'serializer', 'pagination', 'validation'],
            'ideal_answer': 'By using Serializers for data validation, JWT/Token authentication with role-based permissions, pagination for large querysets, rate limiting/throttling to prevent abuse, and generic viewsets with standard HTTP status codes.'
        },
        {
            'id': 'q3',
            'question': 'Explain the Global Interpreter Lock (GIL) in Python and how you handle CPU-heavy vs I/O-heavy operations.',
            'category': 'Core Python Concurrency',
            'key_keywords': ['thread', 'process', 'multiprocessing', 'asyncio', 'gil', 'cpu', 'concurrency'],
            'ideal_answer': 'The GIL prevents multiple native threads from executing Python bytecodes simultaneously. For I/O-heavy operations (network calls, DB queries), threading or asyncio works well. For CPU-bound tasks, multiprocessing or background task queues like Celery should be used.'
        },
        {
            'id': 'q4',
            'question': 'Tell me about a challenging bug or performance bottleneck you resolved in a recent project.',
            'category': 'Behavioral & Problem Solving',
            'key_keywords': ['debug', 'bottleneck', 'optimized', 'solution', 'result', 'resolved', 'metrics'],
            'ideal_answer': 'A structured response using the STAR method: describe the situation, task, specific debugging tools used (e.g. Django Debug Toolbar, profilers, logs), the root cause discovered, and the quantifiable improvement achieved.'
        }
    ],
    'Frontend Developer': [
        {
            'id': 'q1',
            'question': 'Explain how the Virtual DOM works in React and how reconciliation optimizes re-renders.',
            'category': 'Frontend Architecture',
            'key_keywords': ['virtual dom', 'diffing', 'reconciliation', 'render', 'state', 'props', 'component'],
            'ideal_answer': 'React creates an in-memory Virtual DOM tree. When state changes, a new tree is created and compared with the previous tree (diffing algorithm). Only the differences (patches) are updated in the actual DOM.'
        },
        {
            'id': 'q2',
            'question': 'What strategies do you use to optimize web application performance and Core Web Vitals?',
            'category': 'Web Performance',
            'key_keywords': ['lazy loading', 'bundle', 'caching', 'images', 'cdn', 'lcp', 'cls', 'lighthouse'],
            'ideal_answer': 'Code splitting/lazy loading, image compression with modern formats (WebP/AVIF), minimizing JavaScript execution, CDN caching, and optimizing LCP, FID/INP, and CLS.'
        },
        {
            'id': 'q3',
            'question': 'Describe how you manage state across complex components (Context API vs Redux/Zustand).',
            'category': 'State Management',
            'key_keywords': ['state', 'context', 'redux', 'store', 'action', 'reducer', 'props', 'global'],
            'ideal_answer': 'Local component state for isolated UI; React Context for moderate global data like themes/auth; and centralized stores like Redux or Zustand for complex, frequently updated asynchronous application state.'
        },
        {
            'id': 'q4',
            'question': 'How do you ensure responsive, accessible (a11y) design across different devices and screen sizes?',
            'category': 'Accessibility & Responsive Design',
            'key_keywords': ['media query', 'flexbox', 'grid', 'aria', 'semantic', 'screen reader', 'contrast'],
            'ideal_answer': 'Mobile-first CSS with Flexbox/Grid, semantic HTML elements (nav, main, button), proper ARIA attributes, keyboard navigation support, and WCAG contrast compliance.'
        }
    ],
    'Full Stack Developer': [
        {
            'id': 'q1',
            'question': 'Walk through the lifecycle of a web request from browser URL input to server response and rendering.',
            'category': 'System Architecture',
            'key_keywords': ['dns', 'tcp', 'http', 'tls', 'server', 'routing', 'database', 'dom', 'render'],
            'ideal_answer': 'DNS lookup -> TCP 3-way handshake -> TLS negotiation -> HTTP GET request -> Web server/reverse proxy (Nginx) -> Application framework (routing, middleware, controller, DB query) -> HTTP response -> Browser DOM parsing, CSSOM, and render tree execution.'
        },
        {
            'id': 'q2',
            'question': 'How do you structure database schemas and maintain data consistency in relational vs NoSQL databases?',
            'category': 'Database Design',
            'key_keywords': ['acid', 'normalization', 'foreign key', 'index', 'nosql', 'transactions', 'consistency'],
            'ideal_answer': 'In relational DBs, normalization prevents redundancy and ACID transactions guarantee consistency with foreign keys and indexed lookups. In NoSQL, denormalized documents prioritize read speed and horizontal scalability.'
        },
        {
            'id': 'q3',
            'question': 'How do you prevent common web vulnerabilities like XSS, CSRF, and SQL Injection?',
            'category': 'Application Security',
            'key_keywords': ['csrf token', 'sanitization', 'parameterized', 'orm', 'xss', 'cors', 'security'],
            'ideal_answer': 'Using ORMs with parameterized queries to stop SQL injection, CSRF tokens on state-changing requests, escaping HTML and using Content Security Policy (CSP) against XSS, and setting secure HTTP-only cookies.'
        },
        {
            'id': 'q4',
            'question': 'Tell me about how you manage version control, testing, and CI/CD pipelines in your workflow.',
            'category': 'DevOps & Workflow',
            'key_keywords': ['git', 'branch', 'test', 'ci/cd', 'docker', 'deploy', 'pull request', 'automated'],
            'ideal_answer': 'Feature branching and pull request reviews in Git, automated unit/integration tests running on push via GitHub Actions, containerization with Docker, and automated deployment pipelines.'
        }
    ]
}

DEFAULT_QUESTIONS = [
    {
        'id': 'q1',
        'question': 'Can you introduce yourself and explain your technical background and strongest skills?',
        'category': 'Introduction',
        'key_keywords': ['experience', 'projects', 'skills', 'technologies', 'developed', 'learning'],
        'ideal_answer': 'A concise elevator pitch: current educational/professional status, key technical domain, flagship projects worked on, and enthusiasm for problem solving.'
    },
    {
        'id': 'q2',
        'question': 'What has been the most technically challenging project you have worked on, and what was your role in it?',
        'category': 'Technical Depth',
        'key_keywords': ['project', 'architecture', 'challenge', 'solution', 'implemented', 'impact', 'learned'],
        'ideal_answer': 'Clear project context, technical architecture choices, a specific roadblock overcome, and tangible results delivered.'
    },
    {
        'id': 'q3',
        'question': 'How do you approach learning new technologies or adapting when requirements change quickly?',
        'category': 'Adaptability',
        'key_keywords': ['documentation', 'practice', 'adapt', 'feedback', 'prototyping', 'learning'],
        'ideal_answer': 'Reading official documentation, building hands-on POCs/prototypes, seeking mentorship, and breaking down complex specs into manageable sprints.'
    },
    {
        'id': 'q4',
        'question': 'Where do you see yourself technically in the next 2-3 years, and what skills are you actively developing?',
        'category': 'Career Vision',
        'key_keywords': ['growth', 'skills', 'leadership', 'mastery', 'contribute', 'technologies'],
        'ideal_answer': 'Clear progression towards becoming a senior or specialist developer, deepening system architecture skills, and mentoring others.'
    }
]


def get_mock_questions_for_role(role_name):
    for key in INTERVIEW_QUESTION_BANKS:
        if key.lower() in role_name.lower() or role_name.lower() in key.lower():
            return INTERVIEW_QUESTION_BANKS[key]
    return DEFAULT_QUESTIONS


def evaluate_interview_answer(question_obj, user_answer):
    if not user_answer or len(user_answer.strip()) < 10:
        return {
            'score': 20,
            'feedback': 'Answer was too brief or incomplete. In an interview, elaborate with specific technical details and examples.',
            'covered_keywords': [],
            'missed_concepts': question_obj.get('key_keywords', [])[:3]
        }

    answer_lower = user_answer.lower()
    keywords = question_obj.get('key_keywords', [])

    matched_keywords = [kw for kw in keywords if re.search(r'\b' + re.escape(kw) + r'\b', answer_lower)]
    missed_keywords = [kw for kw in keywords if kw not in matched_keywords]

    word_count = len(user_answer.split())
    depth_score = min(35, int((word_count / 40) * 35))
    keyword_score = int((len(matched_keywords) / max(1, len(keywords))) * 55)
    total_score = min(100, depth_score + keyword_score + 10)

    if total_score >= 80:
        feedback = f"Outstanding answer! You effectively articulated key concepts ({', '.join(matched_keywords[:4])}) with good technical clarity."
    elif total_score >= 55:
        feedback = f"Good explanation touching on {', '.join(matched_keywords[:3]) or 'relevant ideas'}. To make this answer stronger, consider addressing: {', '.join(missed_keywords[:3])}."
    else:
        feedback = f"Promising start, but lacked technical depth. Try incorporating concrete terminology such as: {', '.join(missed_keywords[:4])}."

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
            'deliverable': f"Deploy working code to GitHub with complete documentation and automated tests."
        })

    return roadmap_steps


