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