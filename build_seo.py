import os
import html
from datetime import datetime, timezone

BASE_URL = "https://sahilansari-ui.github.io/sarkariphotoresizer"
NOTEPRESS_URL = "https://sahilansari-ui.github.io/notepress/"
BRAND_NAME = "Reb ToolBox"

# Apne Telegram channel ka link yahan daalo (jaise "https://t.me/rebtoolbox"), khali chhodoge toh button hide rahega
TELEGRAM_CHANNEL_URL = "https://t.me/rebtoolbox_in"

# Adsterra ka COPY CODE yahan dono """ ke beech paste karo
AD_CODE = """<script async fetchpriority="high" data-cfasync="false" src="https://bauval.org/21/92cb693e2ae158b574c618b404f75177"></script>
<div id="container-92cb693e2ae158b574c618b404f75177"></div>"""

TOPICS = [
    ("ssc-cgl-photo-signature-resizer", "SSC CGL Photo & Signature Resizer 2027", "SSC CGL", "Photo: 20KB-50KB | Sign: 10KB-20KB", "3.5 x 4.5 cm | 4.0 x 2.0 cm", "Instant SSC CGL 2026-27 form photo and signature converter with zero blur."),
    ("ssc-chsl-gd-photo-resize-20kb-50kb", "SSC CHSL & GD Photo Resizer 2027", "SSC CHSL / GD", "Photo: 20KB-50KB | Sign: 10KB-20KB", "3.5 x 4.5 cm (JPG/JPEG)", "Resize SSC CHSL, GD Constable and MTS application photos in 1 click on phone."),
    ("upsc-cse-photo-signature-resizer", "UPSC CSE & IAS Photo Resizer 2027", "UPSC CSE", "Size: 20KB to 300KB", "350x350 to 1000x1000 px", "Meet exact UPSC OTR photo and signature pixel rules without losing clarity."),
    ("rrb-ntpc-group-d-photo-resizer", "Railway RRB NTPC & Group D Photo Maker 2027", "RAILWAY RRB", "Photo: 30KB-70KB | Sign: 30KB-70KB", "35 x 45 mm | 320x240 px", "Convert mobile selfie into exact RRB NTPC, ALP and Group D upload size."),
    ("ibps-po-sbi-clerk-photo-signature-resizer", "IBPS PO & SBI Clerk Photo Resizer 2027", "BANKING IBPS", "Photo: 20KB-50KB | Sign: 10KB-20KB", "200 x 230 px | 140 x 60 px", "All-in-one banking form photo, signature, thumb and declaration resizer."),
    ("neet-ug-passport-postcard-photo-resizer", "NEET UG Passport & Postcard Photo Resizer 2027", "NEET UG", "Size: 10KB to 200KB", "Passport & 4x6 Inch Postcard", "Resize NEET UG passport photo, 4x6 postcard photo and signature cleanly."),
    ("jee-main-photo-signature-resizer", "JEE Main Photo & Signature Converter 2027", "JEE MAIN", "Photo: 10KB-200KB | Sign: 4KB-30KB", "3.5 x 4.5 cm (JPG)", "NTA JEE Main exact KB photo and signature compressor — 100% browser private."),
    ("cuet-ug-form-photo-signature-resize", "CUET UG Form Photo & Sign Resizer 2027", "CUET UG", "Photo: 10KB-200KB | Sign: 4KB-30KB", "80% Face Clear JPG", "Fast CUET UG application photo and signature size fixer for mobile users."),
    ("pan-card-nsdl-photo-signature-resizer", "NSDL & UTI PAN Card Photo Resizer 2027", "PAN CARD", "Photo: Under 30KB | Sign: Under 50KB", "213 x 213 px (300 DPI)", "Resize photo and signature for NSDL Protean and UTIITSL PAN applications."),
    ("indian-passport-seva-photo-resizer", "Indian Passport Seva Photo Size Maker 2027", "PASSPORT SEVA", "Size: 20KB to 100KB", "2 x 2 Inch (51 x 51 mm)", "Make crisp white-background Passport Seva compliant digital photos free."),
    ("driving-licence-parivahan-photo-resizer", "Parivahan Driving Licence Photo Resizer 2027", "PARIVAHAN DL", "Photo & Sign: 10KB to 20KB", "35 x 45 mm (420 x 525 px)", "Exact Sarathi Parivahan learner and driving licence photo compressor."),
    ("up-police-constable-si-photo-resizer", "UP Police Constable & SI Photo Resizer 2027", "UP POLICE", "Photo: 20KB-50KB | Sign: 5KB-20KB", "3.5 x 4.5 cm | 3.5 x 1.5 cm", "UPPRPB Constable, SI and Radio Operator form photo & sign maker free."),
    ("bihar-ssc-bpsc-photo-signature-resizer", "Bihar SSC & BPSC Photo Resizer 2027", "BIHAR EXAMS", "Photo: Under 25KB | Sign: Under 15KB", "200 x 230 px | 220 x 100 px", "Fix BSSC Inter Level, BPSC TRE and Bihar Police form photo rejections."),
    ("delhi-police-constable-photo-resizer", "Delhi Police Form Photo & Sign Resizer 2027", "DELHI POLICE", "Photo: 20KB-50KB | Sign: 10KB-20KB", "3.5 x 4.5 cm (JPG)", "Quick Delhi Police Constable & Head Constable photo compressor online."),
    ("nda-cds-agniveer-photo-resizer", "NDA, CDS & Agniveer Photo Resizer 2027", "DEFENCE EXAMS", "Photo: 10KB-50KB | Sign: 10KB-20KB", "Passport Size Crisp JPG", "Prepare exact size photos for Join Indian Army Agniveer, NDA and CDS forms."),
    ("ctet-uptet-teacher-form-photo-resizer", "CTET & State TET Photo Resizer 2027", "TEACHING TET", "Photo: 10KB-100KB | Sign: 3KB-30KB", "3.5 x 4.5 cm | 3.5 x 1.5 cm", "Resize CTET, UPTET, SUPER TET and KVS teacher form photos in seconds."),
    ("gate-exam-photo-signature-resizer", "GATE Exam Photo & Signature Resizer 2027", "GATE EXAM", "Photo: 5KB-1MB | Sign: 3KB-1MB", "480 x 640 px (3:4 Ratio)", "Convert photo and signature to exact GATE portal aspect ratio and KB."),
    ("cat-mba-form-photo-signature-resizer", "CAT & MBA Entrance Photo Resizer 2027", "CAT / MBA", "Size: Under 1MB (Clean JPG)", "1200 x 1200 px | 80 x 35 mm", "Prepare sharp high-res passport photos for CAT, XAT and SNAP forms."),
    ("scholarship-nsp-up-photo-resizer", "NSP & UP Scholarship Photo Resizer 2027", "SCHOLARSHIP", "Size: Under 20KB", "Passport Size (JPG/JPEG)", "Compress student photo under 20KB for National & UP Scholarship portals."),
    ("voter-id-nvsp-photo-resizer", "Voter ID Form 6 Photo Resizer 2027", "VOTER ID", "Size: Under 200KB", "4.5 x 3.5 cm Color JPG", "Resize passport photo for ECI Voters Service Portal Form 6 & Form 8."),
    ("resize-photo-to-20kb-online-free", "Compress Photo to Exact 20KB Free 2027", "20KB RESIZER", "Target: 15KB - 20KB Exact", "Custom Pixels or Auto", "Shrink any 5MB phone camera photo to exact 20KB without making it blurry."),
    ("resize-photo-to-50kb-online-free", "Resize Any Photo to 50KB Online 2027", "50KB RESIZER", "Target: 20KB - 50KB Exact", "Custom Width & Height", "Most used 50KB JPG compressor for all Indian government online forms."),
    ("resize-photo-to-100kb-online-free", "Reduce Photo Size to 100KB Online 2027", "100KB RESIZER", "Target: 50KB - 100KB HD", "HD Document & Photo Ready", "Compress documents, marksheets and photos under 100KB inside browser."),
    ("resize-signature-10kb-to-20kb-online", "Signature Resizer 10KB to 20KB 2027", "SIGN RESIZER", "Target: 10KB - 20KB Sharp", "140 x 60 px / 4 x 2 cm", "Make clean white-paper black-ink signatures under 20KB for every exam."),
    ("left-thumb-impression-resizer-20kb-50kb", "Left Thumb Impression Resizer 2027", "THUMB SCAN", "Target: 20KB - 50KB", "240 x 240 px (200 DPI)", "Resize thumb impression for IBPS, SBI, NEET and Railway forms cleanly."),
    ("handwritten-declaration-resizer-50kb-100kb", "Handwritten Declaration Resizer 2027", "DECLARATION", "Target: 50KB - 100KB", "800 x 400 px (Readable)", "Compress IBPS/SBI handwritten declaration under 100KB with readable text."),
    ("convert-photo-to-35x45mm-passport-size", "3.5 x 4.5 cm Passport Size Converter 2027", "3.5x4.5 CM", "Size: 20KB - 50KB", "35 x 45 mm Exact Crop", "Crop and resize any photo to standard Indian 3.5x4.5 cm passport format."),
    ("resize-photo-200x230-pixels-online", "200 x 230 Pixels Photo Converter 2027", "200x230 PX", "Size: 20KB - 50KB", "Exact 200 x 230 Pixels", "One-click 200x230 pixel resizer required by IBPS, SBI, RBI and LIC forms."),
    ("college-university-admission-photo-resizer", "College Admission Photo & Sign Tool 2027", "ADMISSION FORM", "Photo: 20KB-50KB | Sign: 10KB-20KB", "Passport Size JPG", "Instant photo & sign size fixer for IGNOU, DU, BHU and State Universities."),
    ("visa-us-uk-schengen-photo-size-maker", "US, UK & Schengen Visa Photo Maker 2027", "VISA PHOTO", "Size: 50KB - 240KB", "2x2 Inch (600x600 px) / 35x45 mm", "Prepare crisp digital photos for US DS-160, UK and Schengen visa portals."),
]

CSS = """
*{box-sizing:border-box;margin:0;padding:0;font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif}
body{background:#0b1120;color:#e2e8f0;line-height:1.6;padding:18px}
.wrap{max-width:780px;margin:0 auto}
.topbar{display:flex;justify-content:space-between;align-items:center;padding:12px 0 22px;border-bottom:1px solid #1e293b}
.brand{font-weight:800;font-size:18px;color:#34d399;text-decoration:none}
.navlink{color:#94a3b8;text-decoration:none;font-size:14px;font-weight:600}
.hero{background:linear-gradient(145deg,#111c33,#0f172a);border:1px solid #1e293b;border-radius:18px;padding:28px 22px;margin:22px 0;text-align:center}
.badge{display:inline-block;background:#064e3b;color:#34d399;font-size:12px;font-weight:800;padding:5px 14px;border-radius:99px;letter-spacing:.6px;margin-bottom:12px}
h1{font-size:28px;color:#fff;line-height:1.25;margin-bottom:12px}
.sub{color:#cbd5e1;font-size:15px;margin-bottom:22px}
.cta{display:inline-block;background:#10b981;color:#052e16;font-weight:800;font-size:17px;padding:14px 28px;border-radius:12px;text-decoration:none;box-shadow:0 8px 24px rgba(16,185,129,.28)}
.tgbtn{display:inline-block;margin-top:12px;background:#0284c7;color:#fff;font-weight:700;font-size:14px;padding:10px 20px;border-radius:10px;text-decoration:none}
.adbox{margin:20px 0;padding:10px;background:#111827;border:1px solid #1f2937;border-radius:14px;text-align:center}
.specs{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin:22px 0}
.card{background:#111827;border:1px solid #1f2937;border-radius:14px;padding:16px}
.card h3{font-size:13px;color:#94a3b8;text-transform:uppercase;margin-bottom:6px}
.card p{font-size:16px;font-weight:700;color:#fff}
.box{background:#111827;border:1px solid #1f2937;border-radius:16px;padding:20px;margin:18px 0}
.box h2{font-size:19px;color:#fff;margin-bottom:12px}
.box ol{padding-left:20px;color:#cbd5e1}
.box li{margin-bottom:8px}
.promo{background:linear-gradient(135deg,#1e1b4b,#0f172a);border:1px solid #4f46e5;border-radius:16px;padding:20px;margin:22px 0;display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:14px}
.promo h3{color:#a5b4fc;font-size:16px;margin-bottom:4px}
.promo p{color:#cbd5e1;font-size:14px}
.promo a{background:#6366f1;color:#fff;font-weight:700;padding:10px 18px;border-radius:10px;text-decoration:none;font-size:14px;white-space:nowrap}
.rel{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:12px}
.rel a{display:block;background:#0f172a;border:1px solid #1e293b;color:#38bdf8;padding:12px;border-radius:10px;text-decoration:none;font-size:14px;font-weight:600}
footer{text-align:center;color:#64748b;font-size:13px;padding:24px 0}
@media(max-width:600px){.specs,.rel{grid-template-columns:1fr}h1{font-size:23px}}
"""

def main():
    os.makedirs("pages", exist_ok=True)
    today_iso = datetime.now(timezone.utc).date().isoformat()
    urls = [f"{BASE_URL}/"]

    tg_html = ""
    if TELEGRAM_CHANNEL_URL.strip():
        tg_html = f'<br><a class="tgbtn" href="{html.escape(TELEGRAM_CHANNEL_URL.strip())}" target="_blank" rel="noopener">Join {BRAND_NAME} Telegram (Daily Free Tools) &rarr;</a>'

    ad_html = f'<div class="adbox">{AD_CODE}</div>' if "<script" in AD_CODE else ""

    for i, (slug, title, badge, kb_spec, dim_spec, desc_line) in enumerate(TOPICS):
        page_url = f"{BASE_URL}/pages/{slug}.html"
        urls.append(page_url)

        related_links = []
        for offset in (1, 2, 3, 4):
            r_slug, r_title = TOPICS[(i + offset) % len(TOPICS)][:2]
            related_links.append(f'<a href="{r_slug}.html">{html.escape(r_title)} &rarr;</a>')

        page_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{html.escape(title)} ({html.escape(kb_spec)}) — {BRAND_NAME}</title>
  <meta name="description" content="{html.escape(desc_line)} Exact {html.escape(kb_spec)}, {html.escape(dim_spec)}. 100% Free offline browser tool by {BRAND_NAME}.">
  <link rel="canonical" href="{page_url}">
  <meta property="og:title" content="{html.escape(title)} — Free Online Tool">
  <meta property="og:description" content="{html.escape(desc_line)}">
  <meta property="og:type" content="website">
  <meta property="og:url" content="{page_url}">
  <style>{CSS}</style>
</head>
<body>
  <div class="wrap">
    <div class="topbar">
      <a class="brand" href="../index.html">{BRAND_NAME} &bull; Photo Resizer</a>
      <a class="navlink" href="{NOTEPRESS_URL}">NotePress PDF Tool &rarr;</a>
    </div>

    <div class="hero">
      <div class="badge">{html.escape(badge)} OFFICIAL SIZE GUIDE</div>
      <h1>{html.escape(title)}</h1>
      <p class="sub">{html.escape(desc_line)} 100% Free &bull; No Login &bull; Zero Watermark &bull; Works inside phone Chrome.</p>
      <a class="cta" href="../index.html">Open Free Photo &amp; Signature Resizer &rarr;</a>
      {tg_html}
    </div>

    {ad_html}

    <div class="specs">
      <div class="card">
        <h3>Required File Size (KB)</h3>
        <p>{html.escape(kb_spec)}</p>
      </div>
      <div class="card">
        <h3>Required Dimensions</h3>
        <p>{html.escape(dim_spec)}</p>
      </div>
    </div>

    <div class="box">
      <h2>How to Resize {html.escape(badge)} Photo in 30 Seconds</h2>
      <ol>
        <li>Tap <strong>Open Free Photo &amp; Signature Resizer</strong> above.</li>
        <li>Select your photo, signature, or thumb impression from gallery (100% private — nothing uploads to any server).</li>
        <li>Set target size (<strong>{html.escape(kb_spec)}</strong>) and dimensions (<strong>{html.escape(dim_spec)}</strong>).</li>
        <li>Download crisp JPG and upload directly to the official form portal without rejection.</li>
      </ol>
    </div>

    <div class="promo">
      <div>
        <h3>Coaching Notes Printout 80% Sasta Karo</h3>
        <p>PW, Allen, Unacademy ya SSC ke 400+ page black-board PDF ko clean white A4 book banao — bilkul free!</p>
      </div>
      <a href="{NOTEPRESS_URL}">Try NotePress Pro Free &rarr;</a>
    </div>

    <div class="box">
      <h2>More Free Form &amp; Document Tools</h2>
      <div class="rel">
        {''.join(related_links)}
      </div>
    </div>

    <footer>&copy; 2026 {BRAND_NAME} &bull; Client-Side Browser Tool (No File Upload / No Server Storage) &bull; Independent Utility - Not Affiliated with Any Goverment Body</footer>
  </div>
  <script src="https://sahilansari-ui.github.io/share-widget.js" defer></script>
</body>
</html>
"""
        with open(os.path.join("pages", f"{slug}.html"), "w", encoding="utf-8") as f:
            f.write(page_html)

    sm_entries = []
    for idx, u in enumerate(urls):
        prio = "1.0" if idx == 0 else "0.8"
        sm_entries.append(f"  <url>\n    <loc>{u}</loc>\n    <lastmod>{today_iso}</lastmod>\n    <priority>{prio}</priority>\n  </url>")

    with open("sitemap.xml", "w", encoding="utf-8") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "\n".join(sm_entries) + "\n</urlset>\n")

    with open("robots.txt", "w", encoding="utf-8") as f:
        f.write(f"User-agent: *\nAllow: /\nSitemap: {BASE_URL}/sitemap.xml\n")

    print(f"Built {len(TOPICS)} SEO pages + sitemap.xml + robots.txt.")

if __name__ == "__main__":
    main()
