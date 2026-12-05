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

    def test_single_character_and_spam_answer_scoring(self):
        from ai_engine.utils import get_mock_questions_for_role, evaluate_interview_answer
        questions = get_mock_questions_for_role('Python Developer')

        single_char_eval = evaluate_interview_answer(questions[0], "a")
        self.assertEqual(single_char_eval['score'], 0)

        empty_eval = evaluate_interview_answer(questions[0], "   ")
        self.assertEqual(empty_eval['score'], 0)

        spam_eval = evaluate_interview_answer(questions[0], "aaaaaaaaaaaaaaa")
        self.assertEqual(spam_eval['score'], 0)

        short_eval = evaluate_interview_answer(questions[0], "lazy query")
        self.assertEqual(short_eval['score'], 10)

    def test_wrong_and_irrelevant_answers_get_zero(self):
        from ai_engine.utils import get_mock_questions_for_role, evaluate_interview_answer
        questions = get_mock_questions_for_role('Python Developer')

        irrelevant_long = evaluate_interview_answer(
            questions[0],
            "I really enjoy playing cricket and watching movies during the weekend with all my friends."
        )
        self.assertEqual(irrelevant_long['score'], 0)
        self.assertEqual(irrelevant_long['covered_keywords'], [])

        refusal = evaluate_interview_answer(
            questions[0],
            "I don't know the exact answer for this question yet."
        )
        self.assertEqual(refusal['score'], 0)

        wrong_short = evaluate_interview_answer(questions[0], "hello world test")
        self.assertEqual(wrong_short['score'], 0)

    def test_take_mock_interview_rejects_single_character_submission(self):
        from django.urls import reverse
        from ai_engine.utils import get_mock_questions_for_role
        from ai_engine.models import MockInterviewSession

        student = CustomUser.objects.create_user(
            username='interview_student',
            email='interview@test.com',
            password='Password123!',
            role='student'
        )
        questions = get_mock_questions_for_role('Python Developer')
        session = MockInterviewSession.objects.create(
            user=student,
            role='Python Developer',
            questions=questions,
            is_completed=False
        )

        self.client.login(email='interview@test.com', password='Password123!')
        post_data = {f"answer_{q['id']}": "a" for q in questions}
        post_data["answer_q1"] = "Django querysets are lazy and use select_related for SQL joins."

        response = self.client.post(reverse('take_mock_interview', args=[session.id]), post_data)
        self.assertEqual(response.status_code, 200)
        session.refresh_from_db()
        self.assertFalse(session.is_completed)
        self.assertContains(response, "Please write a meaningful answer")
        # Valid answer for q1 should be preserved in the re-rendered form
        self.assertContains(response, "Django querysets are lazy")

    def test_take_mock_interview_accepts_valid_answers(self):
        from django.urls import reverse
        from ai_engine.utils import get_mock_questions_for_role
        from ai_engine.models import MockInterviewSession

        student = CustomUser.objects.create_user(
            username='interview_student2',
            email='interview2@test.com',
            password='Password123!',
            role='student'
        )
        questions = get_mock_questions_for_role('Python Developer')
        session = MockInterviewSession.objects.create(
            user=student,
            role='Python Developer',
            questions=questions,
            is_completed=False
        )

        self.client.login(email='interview2@test.com', password='Password123!')
        post_data = {
            'answer_q1': 'Django querysets use lazy evaluation and database joins with select_related for foreign key performance.',
            'answer_q2': 'In DRF APIs we use JWT authentication, role permission classes, serializers for validation, and throttling.',
            'answer_q3': 'The Python GIL limits threads for CPU work, so we use multiprocessing or asyncio for concurrency.',
            'answer_q4': 'I used logs to debug a database bottleneck, optimized queries, and resolved it with measurable metrics.',
        }

        response = self.client.post(reverse('take_mock_interview', args=[session.id]), post_data)
        self.assertRedirects(response, reverse('interview_report', args=[session.id]))
        session.refresh_from_db()
        self.assertTrue(session.is_completed)
        self.assertGreaterEqual(session.overall_score, 60)

