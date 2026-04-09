from pptx import Presentation
from pptx.util import Inches, Pt
import requests, os, time

def fetch_image(query: str) -> str | None:
    """Fetch educational diagram-like images (not aesthetic)."""

    key = os.getenv("UNSPLASH_ACCESS_KEY")
    if not key:
        return None

    # 🔥 FORCE DIAGRAM-STYLE QUERY
    query = query + " labeled diagram flowchart"

    url = "https://api.unsplash.com/photos/random"
    params = {
        "query": query,
        "client_id": key,
        "orientation": "landscape"
    }

    for attempt in range(3):
        try:
            r = requests.get(
                url,
                params=params,
                timeout=10,
                headers={"User-Agent": "Mozilla/5.0"}
            )

            if r.status_code == 200:
                data = r.json()
                img_url = data["urls"]["regular"]  # better quality

                img_res = requests.get(
                    img_url,
                    timeout=10,
                    headers={"User-Agent": "Mozilla/5.0"}
                )

                if img_res.status_code == 200:
                    os.makedirs("outputs", exist_ok=True)

                    path = f"outputs/img_{query.replace(' ','_')}.jpg"
                    with open(path, "wb") as f:
                        f.write(img_res.content)

                    return path

        except Exception as e:
            print(f"Retry {attempt+1}: {e}")
            time.sleep(2)

    return None


def build_pptx(slides: list[dict], output_path="outputs/presentation.pptx"):
    prs = Presentation()
    prs.slide_width  = Inches(13.33)
    prs.slide_height = Inches(7.5)

    os.makedirs("outputs", exist_ok=True)

    for slide_data in slides:
        slide_type = slide_data.get("type", "concept")

        layout = prs.slide_layouts[1]
        slide = prs.slides.add_slide(layout)

        # 🔹 TITLE
        slide.shapes.title.text = slide_data["title"]
        title_para = slide.shapes.title.text_frame.paragraphs[0]
        title_para.font.size = Pt(34)
        title_para.font.bold = True

        # 🔹 BULLETS (only if concept slide)
        tf = slide.placeholders[1].text_frame
        tf.clear()

        if slide_type != "diagram":
            for i, bullet in enumerate(slide_data["bullets"]):
                p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
                p.text = f"• {bullet}"
                p.font.size = Pt(22)

        # 🔥 SMART IMAGE QUERY
        query = slide_data.get("image_query") or f"{slide_data['title']} labeled diagram"

        try:
            img_path = fetch_image(query)

            if img_path and os.path.exists(img_path):

                # 🔥 BIG IMAGE for diagram slides
                if slide_type == "diagram":
                    slide.shapes.add_picture(
                        img_path,
                        Inches(1), Inches(1.5),
                        width=Inches(10), height=Inches(5)
                    )
                else:
                    # normal placement
                    slide.shapes.add_picture(
                        img_path,
                        Inches(8.5), Inches(1.5),
                        width=Inches(4), height=Inches(4)
                    )

        except Exception as e:
            print("Image skipped:", e)

    prs.save(output_path)
    return output_path