"""Extract every file in documents/ into data/txt/ as markdown-ish text.
PDFs go through docling (layout-aware, tables preserved, OCR for scanned pages).
Pictures inside PDFs are described via Gemini when GEMINI_API_KEY is set.
Non-PDFs: decoded as text when possible, else skipped (content-sniffed, never
extension-based). Requires: pip install docling
"""
import _env  # noqa: F401  (loads pipeline/.env)
import base64
import concurrent.futures
import io
import json
import os
import pathlib
import sys
import urllib.request

ROOT = pathlib.Path(__file__).parent.parent
DOCS = ROOT / "documents"
OUT = pathlib.Path(__file__).parent / "data" / "txt"
OUT.mkdir(parents=True, exist_ok=True)

GEMINI_KEY = os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")
GEMINI_MODEL = os.environ.get("GEMINI_MODEL", "gemini-3.6-flash")
# _env maps CLAUDE_API_KEY -> ANTHROPIC_API_KEY, which the SDK reads itself
CLAUDE_KEY = os.environ.get("ANTHROPIC_API_KEY")
CLAUDE_MODEL = os.environ.get("VISION_MODEL", "claude-opus-5")
VISION = bool(CLAUDE_KEY or GEMINI_KEY)

# staleness banners and KYC ownership tables are sometimes stamped as images, so
# an untranscribed picture can hide the one fact a covenant turns on
PROMPT = ("Transcribe all text in this image verbatim (Russian/English financial document), "
          "preserving table structure with ' | ' separators. If it is a figure/photo, describe "
          "its content in one paragraph. Output only the transcription/description. Do not "
          "include internal or system XML tags in your response.")

_claude = None


def claude_describe(pil_image) -> str:
    global _claude
    if _claude is None:
        import anthropic
        _claude = anthropic.Anthropic(max_retries=5, timeout=300)
    buf = io.BytesIO()
    pil_image.save(buf, format="PNG")
    r = _claude.messages.create(
        model=CLAUDE_MODEL, max_tokens=8000,
        thinking={"type": "disabled"},
        output_config={"effort": "low"},
        messages=[{"role": "user", "content": [
            {"type": "image", "source": {"type": "base64", "media_type": "image/png",
                                         "data": base64.b64encode(buf.getvalue()).decode()}},
            {"type": "text", "text": PROMPT},
        ]}],
    )
    if r.stop_reason == "refusal":
        return "[IMAGE: transcription refused]"
    return "".join(b.text for b in r.content if b.type == "text")


def gemini_describe(pil_image) -> str:
    buf = io.BytesIO()
    pil_image.save(buf, format="PNG")
    body = json.dumps({
        "contents": [{"parts": [
            {"inline_data": {"mime_type": "image/png",
                             "data": base64.b64encode(buf.getvalue()).decode()}},
            {"text": PROMPT},
        ]}]
    }).encode()
    req = urllib.request.Request(
        f"https://generativelanguage.googleapis.com/v1beta/models/{GEMINI_MODEL}:generateContent",
        data=body, headers={"Content-Type": "application/json", "x-goog-api-key": GEMINI_KEY})
    with urllib.request.urlopen(req, timeout=120) as r:
        resp = json.load(r)
    return resp["candidates"][0]["content"]["parts"][0]["text"]


describe = claude_describe if CLAUDE_KEY else gemini_describe


def fix_confusables(t: str) -> str:
    """OCR emits Cyrillic lookalikes inside latin ids (АСС-7806) — normalize."""
    import re
    t = re.sub(r"[АA][СC][СC]-", "ACC-", t)
    t = re.sub(r"[ТT][ХX][НN]-", "TXN-", t)
    t = re.sub(r"[КK][УY][СC]-", "KYC-", t)
    return t


def build_converter():
    from docling.datamodel.base_models import InputFormat
    from docling.datamodel.pipeline_options import EasyOcrOptions, PdfPipelineOptions
    from docling.document_converter import DocumentConverter, PdfFormatOption

    opts = PdfPipelineOptions()
    opts.do_ocr = True
    opts.ocr_options = EasyOcrOptions(lang=["ru", "en"])
    opts.generate_picture_images = VISION  # only render crops if we can describe them
    opts.images_scale = 2.0
    return DocumentConverter(format_options={InputFormat.PDF: PdfFormatOption(pipeline_options=opts)})


def convert_pdf(conv, p: pathlib.Path) -> str:
    res = conv.convert(p)
    doc = res.document
    md = doc.export_to_markdown()
    if VISION:
        imgs = [pic.get_image(doc) for pic in doc.pictures]
        imgs = [i for i in imgs if i is not None]

        def one(img):
            try:
                return f"[IMAGE CONTENT]\n{describe(img)}\n[/IMAGE CONTENT]"
            except Exception as e:  # keep pipeline running; note the failure
                return f"[IMAGE: description failed: {e}]"

        # crops within a document are independent; map preserves order so each
        # transcription lands on its own placeholder
        with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
            for desc in ex.map(one, imgs):
                md = md.replace("<!-- image -->", desc, 1)
    return md


def main():
    conv = build_converter()
    report = {"pdf": 0, "text": 0, "binary_skipped": [], "short": []}
    for p in sorted(DOCS.iterdir()):
        if not p.is_file():
            continue
        dst = OUT / (p.stem + ".txt")
        if p.read_bytes()[:8].startswith(b"%PDF"):
            text = fix_confusables(convert_pdf(conv, p))
            report["pdf"] += 1
            if len(text.strip()) < 50:
                report["short"].append(p.name)
            dst.write_text(text)
            print(f"  {p.name} -> {len(text)} chars", flush=True)
        else:
            try:
                dst.write_text(p.read_bytes().decode("utf-8"))
                report["text"] += 1
            except UnicodeDecodeError:
                report["binary_skipped"].append(p.name)  # e.g. Thumbs.db
    print(report)
    if report["short"]:
        print("WARNING still near-empty after OCR:", report["short"], file=sys.stderr)


if __name__ == "__main__":
    main()
