from dotenv import load_dotenv
import os
import google.generativeai as genai
import time

load_dotenv()

# Configure Gemini
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model = genai.GenerativeModel('models/gemini-2.5-flash')


def narrate_slide(slide: dict) -> str:
    """Generate a friendly teacher-style spoken explanation for one slide."""
    prompt = f"""You are a friendly teacher explaining a slide to students aged 18-22.
Speak in simple, warm, conversational language. 2-3 sentences max.
Avoid jargon. Use an analogy if helpful.

Slide title: {slide['title']}
Key points: {', '.join(slide['bullets'])}

Write ONLY the spoken narration text."""

    response = model.generate_content(
        prompt,
        generation_config=genai.GenerationConfig(
            temperature=0.7,
        )
    )
    return response.text.strip()


def narrate_all(slides: list[dict]) -> list[str]:
    """Call narrate_slide safely with delay + retry (same functionality)."""
    narrations = []

    for slide in slides:
        for attempt in range(3):  # retry up to 3 times
            try:
                narration = narrate_slide(slide)
                narrations.append(narration)
                break
            except Exception as e:
                print(f"Error: {e}, retrying...")
                time.sleep(3)
        else:
            narrations.append("Narration failed")

        time.sleep(3)  # ⏳ IMPORTANT: avoid rate limit

    return narrations