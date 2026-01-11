from django.shortcuts import render
from nlp.pipeline import run_pipeline
from django.conf import settings
from django.contrib.auth.decorators import login_required
from .models import VidNote
import os
import re

BASE_DIR = settings.BASE_DIR


@login_required
def index(request):
    return render(request, "home.html")


@login_required
def result(request):
    notes = None
    error = None
    source = None
    saved_note = None

    if request.method == "POST":
        source = request.POST.get("source")

        try:
            if source == "text":
                text_content = request.POST.get("text_content")

                if text_content and text_content.strip():
                    notes = run_pipeline("text", text_content)

                    saved_note = VidNote.objects.create(
                        user=request.user,
                        video_url="TEXT",
                        video_title="Text Notes",
                        transcript=text_content,
                        gen_notes=notes
                    )
                else:
                    error = "❌ Please enter some text"

            elif source == "pdf":
                pdf_file = request.FILES.get("pdf_file")

                if pdf_file:
                    temp_path = os.path.join(BASE_DIR, "temp.pdf")
                    with open(temp_path, "wb+") as f:
                        for chunk in pdf_file.chunks():
                            f.write(chunk)

                    notes = run_pipeline("pdf", temp_path)

                    saved_note = VidNote.objects.create(
                        user=request.user,
                        video_url="PDF",
                        video_title=pdf_file.name,
                        transcript="PDF Uploaded",
                        gen_notes=notes
                    )
                else:
                    error = "❌ Please upload a PDF file"

            elif source == "youtube":
                video_url = request.POST.get("video_url")
                pattern = r'^(https?\:\/\/)?(www\.youtube\.com|youtu\.be)\/.+$'

                if not video_url:
                    error = "❌ Please enter a YouTube link"
                elif not re.match(pattern, video_url):
                    error = "❌ Invalid YouTube link format"
                else:
                    notes = run_pipeline("youtube", video_url)

                    saved_note = VidNote.objects.create(
                        user=request.user,
                        video_url=video_url,
                        video_title="YouTube Video",
                        transcript="Fetched from YouTube",
                        gen_notes=notes
                    )
            else:
                error = "❌ Invalid source selected"

        except Exception as e:
            error = f"❌ Processing failed: {str(e)}"

    return render(request, "result.html", {
        "notes": notes,
        "error": error,
        "source": source,
        "saved_note": saved_note
    })
    
@login_required
def history(request):
    notes = VidNote.objects.filter(user=request.user).order_by("-created_at")
    return render(request, "history.html", {"notes": notes})    