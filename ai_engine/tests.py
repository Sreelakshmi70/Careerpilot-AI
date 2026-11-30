from django.test import TestCase
from ai_engine.utils import detect_sections, parse_contact_info, analyze_action_verbs_and_metrics, predict_role
from ai_engine.models import ResumeAnalysis
from resumes.models import Resume
from accounts.models import CustomUser
from django.core.files.uploadedfile import SimpleUploadedFile

class AIEngineTests(TestCase):

    def test_contact_parsing(self):
        text = "Contact me at dev@example.com, +1-555-123-4567, https://github.com/developer and linkedin.com/in/dev"
        info = parse_contact_info(text)
        self.assertEqual(info['email'], 'dev@example.com')
        self.assertTrue(info['github'])
        self.assertTrue(info['linkedin'])
        self.assertGreater(info['score'], 5)

    def test_section_detection(self):
        text = "Education: B.Tech Computer Science. Skills: Python, Django. Projects: CareerPilot app. Experience: 2 years."
        sections, score = detect_sections(text)
        self.assertTrue(sections['education'])
        self.assertTrue(sections['skills'])
        self.assertTrue(sections['projects'])
        self.assertTrue(sections['experience'])
        self.assertGreaterEqual(score, 16)

    def test_impact_analysis(self):
        text = "Developed full-stack application and optimized database queries, reducing latency by 35% for 1000 users."
        impact = analyze_action_verbs_and_metrics(text)
        self.assertIn('developed', impact['found_verbs'])
        self.assertIn('optimized', impact['found_verbs'])
        self.assertGreater(impact['metrics_count'], 0)
        self.assertGreater(impact['score'], 5)

    def test_role_prediction(self):
        text = "Proficient in Python, Django, PostgreSQL, REST APIs, Git, Docker."
        role, scores = predict_role(text)
        self.assertIn('Python', role)

    def test_resume_analysis_model(self):
        user = CustomUser.objects.create_user(username='testuser', email='test@test.com', password='password123', role='student')
        sample_file = SimpleUploadedFile("resume.pdf", b"%PDF-1.4 sample content", content_type="application/pdf")
        resume = Resume.objects.create(user=user, title="Software Dev Resume", resume_file=sample_file)

        analysis = ResumeAnalysis.objects.create(
            resume=resume,
            ats_score=85,
            predicted_role="Python Developer",
            matched_skills=["python", "django", "postgresql"],
            missing_skills=["docker"],
            strengths=["Strong backend knowledge"],
            weaknesses=["Add measurable metrics"],
            recommendations="Add Docker and deployment experience."
        )
        self.assertEqual(analysis.ats_score, 85)
        self.assertEqual(analysis.resume.user.email, 'test@test.com')

    def test_mock_interview_evaluation_and_roadmap(self):
        from ai_engine.utils import get_mock_questions_for_role, evaluate_interview_answer, generate_skill_roadmap
        from ai_engine.models import MockInterviewSession

        questions = get_mock_questions_for_role('Python Developer')
        self.assertGreater(len(questions), 0)

        # Test evaluation with strong answer
        eval_result = evaluate_interview_answer(
            questions[0],
            "Querysets in Django are lazy and hit database only when evaluated. Each query performs SQL join for foreign key cache, prefetch_related for reverse relations."
        )
        self.assertGreaterEqual(eval_result['score'], 60)
        self.assertIn('query', eval_result['covered_keywords'])


        # Test roadmap generation
        roadmap = generate_skill_roadmap(['docker', 'celery'], 'Python Developer')
        self.assertEqual(len(roadmap), 4)
        self.assertEqual(roadmap[0]['skill'], 'Docker')

        # Test session model
        user = CustomUser.objects.create_user(username='student2', email='student2@test.com', password='password123', role='student')
        session = MockInterviewSession.objects.create(
            user=user,
            role='Python Developer',
            questions=questions,
            answers={'q1': 'Sample answer'},
            evaluations={'q1': eval_result},
            overall_score=80,
            is_completed=True
        )
        self.assertEqual(session.overall_score, 80)

