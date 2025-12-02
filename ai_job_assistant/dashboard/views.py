from django.shortcuts import render

# Create your views here.
import json
import time
import threading
from django.http import JsonResponse
from django.shortcuts import render
from .models import Resumes, ResumeData, JobPosts, Questions, Answers, Applications, RuntimeLog
from .utils import encrypt_data, decrypt_data, generate_session_token
from .services import (
    resume_parser,
    runtime_controller,
    job_scraper,
    question_extractor,
    ai_qa_generator,
    job_matcher,
    auto_applicator,
    chat_feedback
)

# 🏠 Main Dashboard
def index(request):
    return render(request, "dashboard/index.html")


# 📄 Step 1: Resume Upload + Extraction
def upload_resume(request):
    if request.method == "POST":
        file = request.FILES["file"]
        resume = Resumes.objects.create(filename=file.name)
        parsed_data = resume_parser.parse_resume(file)

        ResumeData.objects.create(
            resume=resume,
            skills=parsed_data.get("skills", ""),
            exp=parsed_data.get("experience", ""),
            education=parsed_data.get("education", "")
        )

        return JsonResponse({"status": "success", "parsed": parsed_data})
    return JsonResponse({"error": "Invalid request"}, status=400)


# ▶️ Step 2–7: AI Engine Runtime Controller
def start_run(request):
    session_id = generate_session_token("system")
    start_time = time.strftime("%Y-%m-%d %H:%M:%S")

    RuntimeLog.objects.create(session_id=session_id, start_time=start_time)
    chat_feedback.send("Starting job search & application process...")

    # Run in background thread
    threading.Thread(target=run_ai_pipeline, args=(session_id,)).start()

    return JsonResponse({"status": "started", "session_id": session_id})


def run_ai_pipeline(session_id):
    """Main AI automation pipeline."""
    try:
        runtime_controller.start_timer(session_id)

        # Step 3: Fetch jobs
        jobs = job_scraper.fetch_jobs()
        JobPosts.objects.bulk_create([
            JobPosts(portal=j["portal"], post_date=j["post_date"]) for j in jobs
        ])
        chat_feedback.send(f"Fetched {len(jobs)} new jobs.")

        # Step 4: Extract questions
        questions = question_extractor.extract_from_jobs(jobs)
        chat_feedback.send(f"Extracted {len(questions)} questions.")

        # Step 5: AI Q&A
        answers = ai_qa_generator.generate_all(questions)
        chat_feedback.send("AI-generated answers completed.")

        # Step 6: Match jobs
        top_jobs = job_matcher.match_resume_to_jobs()
        chat_feedback.send(f"Top {len(top_jobs)} matched jobs selected.")

        # Step 7: Auto-apply
        results = auto_applicator.apply_to_jobs(top_jobs)
        for r in results:
            Applications.objects.create(
                job_id=r["job_id"], portal=r["portal"], status=r["status"]
            )

        chat_feedback.send("All applications completed successfully.")
        runtime_controller.end_timer(session_id)
        chat_feedback.send("Session ended successfully.")

    except Exception as e:
        chat_feedback.send(f"⚠️ Error during AI pipeline: {str(e)}")


def show_applied(request):
    applied = list(Applications.objects.values("job_id", "portal", "status"))
    return JsonResponse({"applied_jobs": applied})


def pause_run(request):
    runtime_controller.pause()
    chat_feedback.send("Session paused by user.")
    return JsonResponse({"status": "paused"})
