from django.shortcuts import render
from gtts import gTTS
import os
from datetime import datetime

def text_to_speech(request):
    audio_file = None
    if request.method == "POST":
        text = request.POST.get("text")
        if text:
            # Unique file name to avoid caching issues
            timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
            audio_filename = f"speech_{timestamp}.mp3"
            audio_path = os.path.join("tts_app/static/tts_app/", audio_filename)
            
            # Generate and save audio
            tts = gTTS(text)
            tts.save(audio_path)

            # Pass file path to template
            audio_file = f"tts_app/{audio_filename}"
    return render(request, "index.html", {"audio_file": audio_file})