from dotenv import load_dotenv
import os
import json
import google.generativeai as genai

load_dotenv()

# Configure Gemini
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model = genai.GenerativeModel('models/gemini-2.5-flash')

def plan_slides(chunks: list[str]) -> list[dict]:
    """Ask LLM to plan a structured slide deck from content chunks."""
    combined = "\n\n".join(chunks[:10])  # limit tokens
    
    prompt = f"""You are an education expert. Given this content, create a slide deck plan.
Return a JSON array of slides. Each slide must have:
- "title": short slide heading
- "bullets": list of 3-4 simple key points
- "image_query": 2-word search term for a relevant image
- "slide_type": one of ["title", "content", "summary"]

Content:
{combined}

Return ONLY valid JSON, no explanation."""

    # We use GenerationConfig to ensure it returns valid JSON
    response = model.generate_content(
        prompt,
        generation_config=genai.GenerationConfig(
            response_mime_type="application/json",
            temperature=0.4,
        )
    )
    
    return json.loads(response.text)
