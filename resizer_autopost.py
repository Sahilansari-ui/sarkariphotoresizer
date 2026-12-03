import io
import json
import os
import sys
import textwrap
import time
import urllib.parse
import urllib.request
from datetime import date, datetime, timedelta, timezone
from PIL import Image, ImageDraw, ImageFont, ImageOps

BASE_URL = "https://sahilansari-ui.github.io/sarkariphotoresizer"
NOTEPRESS_URL = "https://sahilansari-ui.github.io/notepress/"
BRAND_NAME = "Reb ToolBox"
START_DATE = date(2026, 12, 3)

# 30 Topics x 9 Hooks = 270 Unique Posts (90 Days Zero-Repeat at 3/day)
TOPICS = [
    ("ssc-cgl-photo-signature-resizer", "SSC CGL Photo & Sign", "SSC CGL", "20KB-50KB | Sign 10-20KB", "3.5 x 4.5 cm JPG"),
    ("ssc-chsl-gd-photo-resize-20kb-50kb", "SSC CHSL & GD Photo", "SSC CHSL / GD", "20KB-50KB Exact KB", "3.5 x 4.5 cm Clear"),
    ("upsc-cse-photo-signature-resizer", "UPSC CSE & OTR Photo", "UPSC CSE", "20KB to 300KB HD", "350x350 to 1000px"),
    ("rrb-ntpc-group-d-photo-resizer", "Railway RRB NTPC Photo", "RAILWAY RRB", "Photo & Sign 30-70KB", "35 x 45 mm Exact"),
    ("ibps-po-sbi-clerk-photo-signature-resizer", "IBPS PO & SBI Clerk", "BANKING EXAMS", "Photo 20-50KB | Sign 10-20KB", "200x230 px Exact"),
    ("neet-ug-passport-postcard-photo-resizer", "NEET UG Passport & 4x6", "NEET UG", "10KB to 200KB Clean", "Passport + 4x6 Postcard"),
    ("jee-main-photo-signature-resizer", "JEE Main Photo & Sign", "JEE MAIN", "Photo 10-200KB | Sign 4-30KB", "3.5 x 4.5 cm Crisp"),
    ("cuet-ug-form-photo-signature-resize", "CUET UG Form Photo", "CUET UG", "Photo 10-200KB | Sign 4-30KB", "80% Face Clear JPG"),
    ("pan-card-nsdl-photo-signature-resizer", "NSDL & UTI PAN Card", "PAN CARD", "Photo <30KB | Sign <50KB", "213x213 px (300 DPI)"),
    ("indian-passport-seva-photo-resizer", "Indian Passport Seva", "PASSPORT SEVA", "20KB to 100KB Clean", "2 x 2 Inch (51x51mm)"),
    ("driving-licence-parivahan-photo-resizer", "Parivahan DL Photo", "PARIVAHAN DL", "Photo & Sign 10-20KB", "420 x 525 px Exact"),
    ("up-police-constable-si-photo-resizer", "UP Police Form Photo", "UP POLICE", "Photo 20-50KB | Sign 5-20KB", "3.5 x 4.5 cm JPG"),
    ("bihar-ssc-bpsc-photo-signature-resizer", "Bihar SSC & BPSC Form", "BIHAR EXAMS", "Photo <25KB | Sign <15KB", "200 x 230 px Sharp"),
    ("delhi-police-constable-photo-resizer", "Delhi Police Form Photo", "DELHI POLICE", "20KB-50KB | Sign 10-20KB", "3.5 x 4.5 cm JPG"),
    ("nda-cds-agniveer-photo-resizer", "NDA, CDS & Agniveer", "DEFENCE EXAMS", "Photo 10-50KB | Sign 10-20KB", "Crisp Passport JPG"),
    ("ctet-uptet-teacher-form-photo-resizer", "CTET & State TET Photo", "TEACHING TET", "Photo 10-100KB | Sign 3-30KB", "3.5 x 4.5 cm Clear"),
    ("gate-exam-photo-signature-resizer", "GATE Photo & Signature", "GATE EXAM", "5KB-1MB Exact Ratio", "480 x 640 px (3:4)"),
    ("cat-mba-form-photo-signature-resizer", "CAT & MBA Form Photo", "CAT / MBA", "Under 1MB Sharp JPG", "1200 x 1200 px HD"),
    ("scholarship-nsp-up-photo-resizer", "NSP & UP Scholarship", "SCHOLARSHIP", "Under 20KB Exact", "Passport JPG Ready"),
    ("voter-id-nvsp-photo-resizer", "Voter ID Form 6 Photo", "VOTER ID", "Under 200KB Clean", "4.5 x 3.5 cm Color"),
    ("resize-photo-to-20kb-online-free", "Exact 20KB Photo Tool", "20KB RESIZER", "15KB - 20KB Zero Blur", "5MB -> 20KB in 5 Sec"),
    ("resize-photo-to-50kb-online-free", "Exact 50KB Photo Tool", "50KB RESIZER", "20KB - 50KB Exact KB", "All Govt Forms Ready"),
    ("resize-photo-to-100kb-online-free", "100KB Document Resizer", "100KB RESIZER", "50KB - 100KB Readable", "Marksheets & Photos"),
    ("resize-signature-10kb-to-20kb-online", "Signature 10KB-20KB", "SIGN RESIZER", "10KB - 20KB Jet Black", "140x60 px / 4x2 cm"),
    ("left-thumb-impression-resizer-20kb-50kb", "Left Thumb Impression", "THUMB SCAN", "20KB - 50KB Exact", "240 x 240 px (200 DPI)"),
    ("handwritten-declaration-resizer-50kb-100kb", "Handwritten Declaration", "DECLARATION", "50KB - 100KB Readable", "800 x 400 px Sharp"),
    ("convert-photo-to-35x45mm-passport-size", "3.5x4.5 cm Passport Crop", "3.5x4.5 CM", "20KB - 50KB Exact", "Standard Indian Size"),
    ("resize-photo-200x230-pixels-online", "200x230 Pixel Converter", "200x230 PX", "20KB - 50KB Exact", "IBPS / SBI / LIC Ready"),
    ("college-university-admission-photo-resizer", "College Admission Photo", "ADMISSION", "Photo 20-50KB | Sign 10-20KB", "IGNOU / DU / BHU"),
    ("visa-us-uk-schengen-photo-size-maker", "US, UK & Schengen Visa", "VISA PHOTO", "50KB - 240KB HD", "2x2 Inch / 35x45 mm"),
]

HOOKS = [
    ("Fix {topic} Rejection in 10 Seconds", "Resize {topic} to exact KB & pixels free on phone — zero upload error!"),
    ("Phone Se {topic} Exact KB Mein Banao", "No cyber cafe needed! Convert any selfie into {topic} inside Chrome."),
    ("Stop Paying Cyber Cafe for {topic}", "Make studio-sharp {topic} in 1 click without losing face clarity."),
    ("Zero-Blur {topic} Size Converter Free", "Shrink 5MB phone photo for {topic} without turning text or face blurry."),
    ("1-Click {topic} Compressor (100% Private)", "Your photo never leaves your phone — instant {topic} resize tool."),
    ("Official {topic} KB & Pixel Fixer", "Portal rejecting your upload? Fix {topic} size rules in 10 seconds."),
    ("Best Free Mobile Tool for {topic}", "Works offline in phone browser — no app download, no watermark for {topic}."),
    ("Instant {topic} Photo & Sign Maker", "Get exact dimensions and file size for {topic} before the form deadline."),
    ("Smart Aspirant Hack for {topic}", "Save time & money — resize {topic} cleanly right from your mobile gallery."),
]

AI_SCENES = [
    "confident young Indian female student at a bright modern wooden desk filling an online exam form on sleek laptop, smiling warmly, coffee cup, natural window sunlight, photorealistic editorial vertical portrait",
    "stylish young Indian woman in smart casual attire holding her smartphone happily in a sunlit aesthetic home office with indoor plants and laptop, crisp natural daylight, realistic lifestyle photo",
    "young Indian professional woman sitting at a clean minimalist desk with passport, neat documents and laptop, bright airy office aesthetic, warm golden hour light, ultra realistic photography",
    "aesthetic bright workspace flatlay with sleek laptop, smartphone, passport booklet, black pen and neat white desk organizer, soft morning shadows, modern lifestyle photography",
    "smart young Indian female aspirant wearing glasses working calmly on a laptop at a cozy sunlit cafe table, natural warm tones, high quality vertical editorial photo",
    "clean modern desk setup with smartphone, sleek laptop displaying clean form UI, coffee mug and notebook, sunlit airy room aesthetic, photorealistic vertical shot",
]

TG_OPENERS = [
    "📸 <b>Cyber Cafe Jaane Ki Zaroorat Nahi!</b>",
    "⚡ <b>Form Photo Upload Error 10 Second Mein Fix!</b>",
    "🔥 <b>Phone Se Exact KB Photo &amp; Sign Banao!</b>",
    "✅ <b>Zero Blur • Exact Pixel • 100% Private!</b>",
    "🚀 <b>Sarkari Form, PAN &amp; Passport Photo Hack!</b>",
    "💡 <b>5MB Phone Photo Ko 20KB/50KB Banao Free!</b>",
]

THEMES = [
    ("#0b1120", "#10b981", "#6ee7b7", "#064e3b"),
    ("#0f172a", "#3b82f6", "#93c5fd", "#1e3a8a"),
    ("#140f24", "#8b5cf6", "#c4b5fd", "#2e1065"),
    ("#18100c", "#f59e0b", "#fde68a", "#451a03"),
    ("#160c14", "#ec4899", "#f9a8d4", "#500724"),
]

def load_font(size, bold=False):
    candidates = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
    ]
    for path in candidates:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default(size=size)

def fetch_ai_background(scene_prompt, seed):
    url = (
        "https://image.pollinations.ai/prompt/"
        + urllib.parse.quote(scene_prompt)
        + f"?width=1000&height=1500&seed={seed}&nologo=true"
    )
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (compatible; RebToolBox/2.0)"})
    try:
        with urllib.request.urlopen(req, timeout=28) as resp:
            raw = resp.read()
        im = Image.open(io.BytesIO(raw)).convert("RGB")
        if im.width >= 400 and im.height >= 400:
            resample = getattr(Image, "Resampling", Image).LANCZOS
            return ImageOps.fit(im, (1000, 1500), method=resample)
    except Exception as e:
        print(f"AI image fallback triggered (safe): {e}")
    return None

def render_ai_lifestyle(bg, badge, headline, kb_spec, dim_spec):
    overlay = Image.new("RGBA", (1000, 1500), (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    for y in range(0, 260):
        alpha = int(185 * (1 - y / 260))
        od.line([(0, y), (1000, y)], fill=(8, 12, 24, alpha))
    for y in range(610, 1500):
        alpha = int(244 * min(1.0, (y - 610) / 470))
        od.line([(0, y), (1000, y)], fill=(8, 12, 24, alpha))

    img = Image.alpha_composite(bg.convert("RGBA"), overlay).convert("RGB")
    draw = ImageDraw.Draw(img)

    f_badge = load_font(28, bold=True)
    f_title = load_font(64, bold=True)
    f_sub = load_font(34, bold=False)
    f_cta = load_font(36, bold=True)
    f_url = load_font(25, bold=False)

    draw.rounded_rectangle([58, 56, 470, 120], radius=32, fill="#10b981")
    draw.text((88, 72), badge, fill="#052e16", font=f_badge)
    draw.rounded_rectangle([685, 56, 942, 120], radius=32, fill="#0f172a", outline="#38bdf8", width=2)
    draw.text((718, 72), BRAND_NAME, fill="#ffffff", font=f_badge)

    draw.rounded_rectangle([58, 780, 620, 842], radius=16, fill="#f59e0b")
    draw.text((84, 795), kb_spec[:28].upper(), fill="#1c1917", font=f_badge)

    lines = textwrap.wrap(headline, width=20)[:3]
    y = 868
    for line in lines:
        draw.text((58, y), line, fill="#ffffff", font=f_title)
        y += 80

    draw.text((58, max(1125, y + 20)), f"Size: {dim_spec} • 100% Free & Private", fill="#cbd5e1", font=f_sub)

    draw.rounded_rectangle([58, 1255, 942, 1365], radius=24, fill="#10b981")
    draw.text((210, 1290), "RESIZE PHOTO FREE ->", fill="#052e16", font=f_cta)
    draw.text((155, 1405), "sahilansari-ui.github.io/sarkariphotoresizer", fill="#cbd5e1", font=f_url)
    return img

def render_error_vs_fixed(badge, headline, kb_spec, dim_spec):
    img = Image.new("RGB", (1000, 1500), "#f8fafc")
    draw = ImageDraw.Draw(img)

    f_badge = load_font(28, bold=True)
    f_title = load_font(56, bold=True)
    f_lbl = load_font(30, bold=True)
    f_txt = load_font(28, bold=False)
    f_big = load_font(40, bold=True)
    f_cta = load_font(36, bold=True)
    f_url = load_font(25, bold=False)

    draw.rectangle([0, 0, 1000, 340], fill="#0f172a")
    draw.rounded_rectangle([55, 45, 440, 105], radius=30, fill="#064e3b", outline="#34d399", width=2)
    draw.text((82, 60), badge, fill="#6ee7b7", font=f_badge)
    draw.text((715, 60), BRAND_NAME, fill="#94a3b8", font=f_badge)

    lines = textwrap.wrap(headline, width=23)[:3]
    y = 128
    for line in lines:
        draw.text((55, y), line, fill="#ffffff", font=f_title)
        y += 66

    # Left: Rejected card
    draw.rounded_rectangle([55, 385, 480, 960], radius=26, fill="#111827", outline="#ef4444", width=5)
    draw.rounded_rectangle([85, 415, 395, 475], radius=14, fill="#dc2626")
    draw.text((105, 429), "PORTAL REJECTED", fill="#ffffff", font=f_lbl)
    draw.rounded_rectangle([85, 515, 450, 725], radius=16, fill="#1f2937", outline="#ef4444", width=2)
    draw.text((120, 560), "File Size: 4.8 MB", fill="#fca5a5", font=f_lbl)
    draw.text((120, 615), "ERROR: Max 50KB", fill="#ef4444", font=f_txt)
    draw.text((120, 665), "Wrong Pixel Ratio!", fill="#fca5a5", font=f_txt)
    draw.text((88, 780), "x  Upload Failed", fill="#fca5a5", font=f_txt)
    draw.text((88, 830), "x  Blurry Compression", fill="#fca5a5", font=f_txt)
    draw.text((88, 880), "x  Pay Cyber Cafe", fill="#fca5a5", font=f_txt)

    # Right: Accepted card
    draw.rounded_rectangle([520, 385, 945, 960], radius=26, fill="#ffffff", outline="#10b981", width=5)
    draw.rounded_rectangle([550, 415, 895, 475], radius=14, fill="#059669")
    draw.text((575, 429), "INSTANT ACCEPTED", fill="#ffffff", font=f_lbl)
    draw.rounded_rectangle([550, 515, 915, 725], radius=16, fill="#ecfdf5", outline="#10b981", width=3)
    draw.text((580, 560), "EXACT KB READY", fill="#047857", font=f_lbl)
    draw.text((580, 615), kb_spec[:24], fill="#065f46", font=f_txt)
    draw.text((580, 665), dim_spec[:24], fill="#065f46", font=f_txt)
    draw.text((552, 780), "✓  1-Click Exact KB", fill="#047857", font=f_txt)
    draw.text((552, 830), "✓  Studio Sharp Face", fill="#047857", font=f_txt)
    draw.text((552, 880), "✓  100% Free on Phone", fill="#047857", font=f_txt)

    draw.rounded_rectangle([55, 1005, 945, 1170], radius=24, fill="#d1fae5", outline="#10b981", width=3)
    draw.text((90, 1030), kb_spec[:34], fill="#064e3b", font=f_big)
    draw.text((90, 1100), f"Dimensions: {dim_spec} • Works in Chrome", fill="#065f46", font=f_txt)

    draw.rounded_rectangle([55, 1215, 945, 1335], radius=24, fill="#0f172a")
    draw.text((185, 1254), "OPEN FREE RESIZER ->", fill="#34d399", font=f_cta)
    draw.text((155, 1385), "sahilansari-ui.github.io/sarkariphotoresizer", fill="#475569", font=f_url)
    return img

def render_white_spec_sheet(badge, headline, kb_spec, dim_spec):
    img = Image.new("RGB", (1000, 1500), "#fffef8")
    draw = ImageDraw.Draw(img)

    for y in range(80, 1460, 55):
        draw.line([(40, y), (960, y)], fill="#e2e8f0", width=2)
    draw.line([(120, 40), (120, 1460)], fill="#93c5fd", width=3)

    f_badge = load_font(28, bold=True)
    f_title = load_font(62, bold=True)
    f_big = load_font(44, bold=True)
    f_sub = load_font(34, bold=False)
    f_cta = load_font(36, bold=True)
    f_url = load_font(25, bold=False)

    draw.rounded_rectangle([145, 70, 540, 132], radius=16, fill="#0f172a")
    draw.text((172, 85), badge, fill="#34d399", font=f_badge)
    draw.text((730, 85), BRAND_NAME, fill="#475569", font=f_badge)

    draw.rectangle([145, 225, 920, 310], fill="#bbf7d0")
    lines = textwrap.wrap(headline, width=18)[:4]
    y = 220
    for line in lines:
        draw.text((150, y), line, fill="#0f172a", font=f_title)
        y += 80

    box_y = max(605, y + 40)
    draw.rounded_rectangle([145, box_y, 925, box_y + 225], radius=24, fill="#0f172a")
    draw.text((185, box_y + 26), "OFFICIAL UPLOAD RULES:", fill="#94a3b8", font=f_badge)
    draw.text((185, box_y + 76), kb_spec[:30], fill="#34d399", font=f_big)
    draw.text((185, box_y + 150), f"Dimensions: {dim_spec[:30]}", fill="#e2e8f0", font=f_badge)

    bullets = [
        "✓  Photo, Signature & Thumb Ready",
        "✓  No Server Upload — 100% Private",
        "✓  Zero Login • Zero Watermark",
    ]
    by = box_y + 275
    for b in bullets:
        draw.text((155, by), b, fill="#1e293b", font=f_sub)
        by += 68

    draw.rounded_rectangle([145, 1220, 925, 1335], radius=24, fill="#059669")
    draw.text((225, 1256), "RESIZE FREE IN 10 SEC ->", fill="#ffffff", font=f_cta)
    draw.text((175, 1385), "sahilansari-ui.github.io/sarkariphotoresizer", fill="#475569", font=f_url)
    return img

def render_editorial_bold(seq, badge, headline, kb_spec, dim_spec):
    bg_col, accent_col, light_col, box_col = THEMES[seq % len(THEMES)]
    img = Image.new("RGB", (1000, 1500), bg_col)
    draw = ImageDraw.Draw(img)

    f_badge = load_font(30, bold=True)
    f_title = load_font(64, bold=True)
    f_big = load_font(42, bold=True)
    f_sub = load_font(34, bold=False)
    f_cta = load_font(36, bold=True)
    f_url = load_font(25, bold=False)

    draw.rounded_rectangle([32, 32, 968, 1468], radius=38, outline=accent_col, width=5)
    draw.rounded_rectangle([72, 82, 520, 152], radius=35, fill=box_col, outline=accent_col, width=2)
    draw.text((102, 100), badge, fill=light_col, font=f_badge)
    draw.text((690, 100), BRAND_NAME, fill="#cbd5e1", font=f_badge)

    lines = textwrap.wrap(headline, width=18)[:4]
    y = 220
    for line in lines:
        draw.text((76, y), line, fill="#ffffff", font=f_title)
        y += 84

    cy = max(615, y + 35)
    draw.rounded_rectangle([72, cy, 928, cy + 215], radius=24, fill=box_col, outline=light_col, width=3)
    draw.text((108, cy + 32), kb_spec[:32], fill=light_col, font=f_big)
    draw.text((108, cy + 115), f"Size: {dim_spec[:34]}", fill="#ffffff", font=f_sub)

    bullets = [
        "✓  5MB Selfie -> Exact 20KB / 50KB",
        "✓  Photo, Signature, Thumb & PAN",
        "✓  100% Free Inside Phone Browser",
    ]
    by = cy + 265
    for b in bullets:
        draw.text((86, by), b, fill="#e2e8f0", font=f_sub)
        by += 72

    draw.rounded_rectangle([72, 1220, 928, 1335], radius=24, fill=accent_col)
    draw.text((205, 1256), "RESIZE PHOTO FREE ->", fill="#ffffff", font=f_cta)
    draw.text((155, 1385), "sahilansari-ui.github.io/sarkariphotoresizer", fill="#94a3b8", font=f_url)
    return img

def build_post():
    os.makedirs("pins", exist_ok=True)
    ist_now = datetime.now(timezone.utc) + timedelta(hours=5, minutes=30)
    today = ist_now.date()

    # Matches 10:30 AM, 4:30 PM, 9:30 PM IST schedule
    if ist_now.hour < 13:
        slot = 0
    elif ist_now.hour < 19:
        slot = 1
    else:
        slot = 2

    day_num = max(0, (today - START_DATE).days)
    seq = (day_num * 3 + slot) % (len(TOPICS) * len(HOOKS))

    slug, topic_name, badge, kb_spec, dim_spec = TOPICS[seq % len(TOPICS)]
    hook_title_tmpl, hook_desc_tmpl = HOOKS[(seq // len(TOPICS)) % len(HOOKS)]

    headline = hook_title_tmpl.format(topic=topic_name)
    hook_desc = hook_desc_tmpl.format(topic=topic_name)

    d_str = today.strftime("%Y%m%d")
    filename = f"auto_{d_str}_{slot + 1}.jpg"
    out_path = os.path.join("pins", filename)

    style_idx = seq % 4
    img = None
    if style_idx == 0:
        scene = AI_SCENES[(seq // 4) % len(AI_SCENES)]
        bg = fetch_ai_background(scene, seed=5000 + seq * 41)
        if bg is not None:
            img = render_ai_lifestyle(bg, badge, headline, kb_spec, dim_spec)
    if img is None:
        if style_idx == 1:
            img = render_error_vs_fixed(badge, headline, kb_spec, dim_spec)
        elif style_idx == 2:
            img = render_white_spec_sheet(badge, headline, kb_spec, dim_spec)
        else:
            img = render_editorial_bold(seq, badge, headline, kb_spec, dim_spec)

    img.save(out_path, "JPEG", quality=88, optimize=True)

    cutoff = today - timedelta(days=5)
    for fname in os.listdir("pins"):
        if fname.startswith("auto_") and fname.endswith(".jpg") and fname != filename:
            parts = fname.split("_")
            if len(parts) >= 2 and len(parts[1]) == 8 and parts[1].isdigit():
                try:
                    fdate = datetime.strptime(parts[1], "%Y%m%d").date()
                    if fdate < cutoff:
                        os.remove(os.path.join("pins", fname))
                except ValueError:
                    pass

    page_url = f"{BASE_URL}/pages/{slug}.html"
    pin_link = f"{page_url}?utm_source=pinterest&utm_medium=auto&post={d_str}_{slot + 1}"
    img_url = f"{BASE_URL}/pins/{filename}"

    opener = TG_OPENERS[seq % len(TG_OPENERS)]
    tg_caption = (
        f"{opener}\n\n"
        f"📌 <b>{headline}</b>\n\n"
        f"✨ {hook_desc}\n\n"
        f"📏 <b>File Size:</b> {kb_spec}\n"
        f"🖼️ <b>Dimensions:</b> {dim_spec}\n"
        f"✅ 100% Free • Zero Watermark • Phone Browser Ready\n\n"
        f"👇 <b>Neeche button dabakar 10 second mein resize karo!</b>"
    )

    pin_desc = (
        f"{headline}. {hook_desc} Exact {kb_spec} | {dim_spec}. "
        f"100% Free Sarkari Form, SSC, UPSC, PAN Card, Passport & Signature Photo Resizer by {BRAND_NAME}. "
        f"#SarkariForm #PhotoResizer #SSC #UPSC #PANCard #PassportPhoto #RebToolBox"
    )

    meta = {
        "site": "resizer",
        "seq": seq,
        "generated_at": ist_now.isoformat(),
        "title": headline[:100],
        "description": pin_desc[:500],
        "link": pin_link,
        "page_url": page_url,
        "image_url": img_url,
        "image_path": out_path,
        "alt_text": f"{headline} - {BRAND_NAME} Free Online Photo Resizer"[:500],
        "telegram_caption": tg_caption[:1000],
    }
    with open("last_post.json", "w", encoding="utf-8") as f:
        json.dump(meta, f, ensure_ascii=False, indent=2)

    print(f"Built Resizer post #{seq + 1} (style {style_idx}): {out_path}")

def send_telegram_photo(token, chat_id, meta):
    boundary = "----RebToolBoxResizerBoundary12345"
    reply_markup = json.dumps({
        "inline_keyboard": [
            [{"text": "🚀 Resize Photo & Sign Free", "url": meta["page_url"]}],
            [{"text": "📚 Free NotePress PDF Notes Tool", "url": NOTEPRESS_URL}],
        ]
    })

    fields = {
        "chat_id": chat_id,
        "caption": meta["telegram_caption"],
        "parse_mode": "HTML",
        "reply_markup": reply_markup,
    }

    parts = []
    for k, v in fields.items():
        parts.append(f"--{boundary}\r\n".encode("utf-8"))
        parts.append(f'Content-Disposition: form-data; name="{k}"\r\n\r\n'.encode("utf-8"))
        parts.append(f"{v}\r\n".encode("utf-8"))

    with open(meta["image_path"], "rb") as img_f:
        img_bytes = img_f.read()

    parts.append(f"--{boundary}\r\n".encode("utf-8"))
    parts.append(b'Content-Disposition: form-data; name="photo"; filename="post.jpg"\r\n')
    parts.append(b"Content-Type: image/jpeg\r\n\r\n")
    parts.append(img_bytes)
    parts.append(f"\r\n--{boundary}--\r\n".encode("utf-8"))

    body = b"".join(parts)
    url = f"https://api.telegram.org/bot{token}/sendPhoto"
    req = urllib.request.Request(
        url,
        data=body,
        headers={"Content-Type": f"multipart/form-data; boundary={boundary}"},
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        print("Telegram Photo+Buttons sent:", resp.status)

def wait_for_image_live(img_url, max_wait=90):
    print(f"Waiting for GitHub Pages to serve: {img_url}")
    deadline = time.time() + max_wait
    while time.time() < deadline:
        try:
            req = urllib.request.Request(img_url, method="HEAD", headers={"User-Agent": "RebToolBox/2.0"})
            with urllib.request.urlopen(req, timeout=10) as resp:
                if resp.status == 200:
                    print("Image is LIVE on GitHub Pages (200 OK)!")
                    return True
        except Exception:
            pass
        time.sleep(5)
    print("Warning: wait timed out, proceeding with webhook.")
    return False

def send_make_webhook(webhook_url, meta):
    payload = json.dumps({
        "site": meta["site"],
        "title": meta["title"],
        "description": meta["description"],
        "link": meta["link"],
        "image_url": meta["image_url"],
        "alt_text": meta["alt_text"],
    }).encode("utf-8")
    req = urllib.request.Request(
        webhook_url,
        data=payload,
        headers={"Content-Type": "application/json", "User-Agent": "RebToolBox/2.0"},
    )
    with urllib.request.urlopen(req, timeout=25) as resp:
        print("Make.com Webhook triggered:", resp.status)

def publish_post():
    with open("last_post.json", "r", encoding="utf-8") as f:
        meta = json.load(f)

    token = os.environ.get("TELEGRAM_BOT_TOKEN", "").strip()
    chat_id = os.environ.get("TELEGRAM_CHAT_ID", "").strip()
    webhook_url = os.environ.get("MAKE_WEBHOOK_URL", "").strip()

    if not token or not chat_id:
        print("ERROR: TELEGRAM_BOT_TOKEN ya TELEGRAM_CHAT_ID missing hai.")
        sys.exit(1)

    send_telegram_photo(token, chat_id, meta)

    if webhook_url:
        wait_for_image_live(meta["image_url"])
        send_make_webhook(webhook_url, meta)
    else:
        print("ERROR: MAKE_WEBHOOK_URL secret missing hai.")
        sys.exit(1)

if __name__ == "__main__":
    if "--build" in sys.argv:
        build_post()
    elif "--publish" in sys.argv:
        publish_post()
    else:
        build_post()
        publish_post()
