"""Role-specific and fallback interview question banks for AI Mock Interviews."""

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
