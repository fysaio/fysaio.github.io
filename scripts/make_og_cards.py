import base64
import subprocess
import tempfile
from pathlib import Path
from PIL import Image

CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "assets" / "og"
OUT_DIR.mkdir(parents=True, exist_ok=True)

portrait_b64 = base64.b64encode((ROOT / "assets" / "me-ink.png").read_bytes()).decode("ascii")
grain_b64 = base64.b64encode((ROOT / "assets" / "grain.png").read_bytes()).decode("ascii")

HOME_HTML = f"""<!DOCTYPE html>
<html><head><meta charset="utf-8">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@500;700;800&display=swap" rel="stylesheet">
<style>
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:1200px;height:630px;overflow:hidden;position:relative;font-family:'Inter',system-ui,sans-serif;background:#F4B21B;color:#17141C}}
.grain{{position:absolute;inset:0;background:url("data:image/png;base64,{grain_b64}") repeat;pointer-events:none;z-index:10}}
.patch{{position:absolute;right:36px;top:24px;width:300px;height:210px;background-color:#8db4f0;background-image:radial-gradient(#1f4fc2 2.6px,transparent 3px);background-size:16px 16px;transform:rotate(2deg)}}
.strip{{position:absolute;left:-20px;right:-20px;bottom:14px;height:44px;background:#6B2FD0;border-top:2px solid #17141C;border-bottom:2px solid #17141C;transform:rotate(-1deg);display:flex;align-items:center;padding:0 90px;color:#F3ECD9;font-weight:800;font-size:16px;letter-spacing:.14em;z-index:4}}
.card-wrap{{position:absolute;inset:58px 80px 76px 80px;z-index:3}}
.tab{{position:absolute;left:36px;top:-24px;width:116px;height:26px;background:#F3ECD9;border:2.5px solid #17141C;border-bottom:none;border-radius:12px 12px 0 0;z-index:4}}
.card{{position:relative;width:100%;height:100%;background:#F3ECD9;border:2.5px solid #17141C;border-radius:6px;padding:38px 42px 46px;display:grid;grid-template-columns:1fr 245px;gap:32px;align-items:center;clip-path:polygon(0 0,100% 0,100% 96%,96% 99%,92% 96%,88% 99%,84% 96%,80% 99%,76% 96%,72% 99%,68% 96%,64% 99%,60% 96%,56% 99%,52% 96%,48% 99%,44% 96%,40% 99%,36% 96%,32% 99%,28% 96%,24% 99%,20% 96%,16% 99%,12% 96%,8% 99%,4% 96%,0 99%)}}
.tape{{position:absolute;right:24px;top:-12px;width:96px;height:28px;background:rgba(232,219,170,.9);transform:rotate(12deg);box-shadow:0 1px 2px rgba(0,0,0,.18);z-index:5}}
.tag{{display:inline-block;font-weight:800;font-size:13px;letter-spacing:.04em;text-transform:uppercase;background:#C9A7F0;border-left:5px solid #17141C;padding:3px 10px;margin-bottom:14px}}
h1{{font-size:56px;line-height:.98;letter-spacing:-.04em;font-weight:800}}
.hl{{background:linear-gradient(177deg,transparent 10%,#7CF59A 10%,#7CF59A 92%,transparent 92%);padding:0 .1em;border-radius:3px}}
.sub{{margin-top:16px;font-size:21px;font-weight:700;color:#17141C}}
.desc{{margin-top:6px;font-size:19px;font-weight:500;color:#4a4552}}
.portrait{{position:relative;transform:rotate(2.5deg);justify-self:end}}
.portrait img{{display:block;width:225px;height:auto;image-rendering:pixelated;background:#F3ECD9;border:2px solid #17141C;padding:8px;box-shadow:0 6px 0 -2px rgba(23,20,28,.16)}}
.ptape{{position:absolute;left:50%;top:-14px;margin-left:-45px;width:90px;height:24px;background:rgba(232,219,170,.9);transform:rotate(-5deg)}}
</style></head><body>
<div class="patch"></div>
<div class="card-wrap">
  <div class="tab"></div>
  <div class="tape"></div>
  <div class="card">
    <div>
      <span class="tag">Software &amp; Policy</span>
      <h1>Praise <span class="hl">Oluwafisayo</span> Omosanya</h1>
      <p class="sub">Software developer and writer</p>
      <p class="desc">Technology, policy and Africa's digital economy</p>
    </div>
    <div class="portrait"><div class="ptape"></div><img src="data:image/png;base64,{portrait_b64}"></div>
  </div>
</div>
<div class="strip">TECHNOLOGY  /  POLICY  /  SYSTEMS  /  AFRICA  /  BUILD IN PUBLIC</div>
<div class="grain"></div>
</body></html>"""


def essay_html(title_main: str, title_hl: str) -> str:
    return f"""<!DOCTYPE html>
<html><head><meta charset="utf-8">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@500;700;800&display=swap" rel="stylesheet">
<style>
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:1200px;height:630px;overflow:hidden;position:relative;font-family:'Inter',system-ui,sans-serif;background:#E9A9EE;color:#17141C}}
.grain{{position:absolute;inset:0;background:url("data:image/png;base64,{grain_b64}") repeat;pointer-events:none;z-index:10}}
.patch{{position:absolute;right:40px;top:24px;width:280px;height:190px;background-color:#F4B21B;background-image:radial-gradient(#B97F00 2.6px,transparent 3px);background-size:16px 16px;transform:rotate(-3deg)}}
.strip{{position:absolute;left:-20px;right:-20px;bottom:14px;height:44px;background:#6B2FD0;border-top:2px solid #17141C;border-bottom:2px solid #17141C;transform:rotate(-1deg);display:flex;align-items:center;justify-content:space-between;padding:0 90px;color:#F3ECD9;font-weight:800;font-size:16px;letter-spacing:.1em;z-index:4}}
.card-wrap{{position:absolute;inset:58px 80px 76px 80px;z-index:3}}
.tab{{position:absolute;left:36px;top:-24px;width:116px;height:26px;background:#F3ECD9;border:2.5px solid #17141C;border-bottom:none;border-radius:12px 12px 0 0;z-index:4}}
.card{{position:relative;width:100%;height:100%;background:#F3ECD9;border:2.5px solid #17141C;border-radius:6px;padding:44px 52px 52px;display:flex;flex-direction:column;justify-content:space-between;clip-path:polygon(0 0,100% 0,100% 96%,96% 99%,92% 96%,88% 99%,84% 96%,80% 99%,76% 96%,72% 99%,68% 96%,64% 99%,60% 96%,56% 99%,52% 96%,48% 99%,44% 96%,40% 99%,36% 96%,32% 99%,28% 96%,24% 99%,20% 96%,16% 99%,12% 96%,8% 99%,4% 96%,0 99%)}}
.tape{{position:absolute;right:24px;top:-12px;width:96px;height:28px;background:rgba(232,219,170,.9);transform:rotate(12deg);box-shadow:0 1px 2px rgba(0,0,0,.18);z-index:5}}
.tag{{display:inline-block;font-weight:800;font-size:14px;letter-spacing:.04em;text-transform:uppercase;background:#F4B21B;border-left:5px solid #17141C;padding:4px 12px;margin-bottom:18px;align-self:flex-start}}
h1{{font-size:66px;line-height:1.0;letter-spacing:-.04em;font-weight:800;max-width:16ch}}
.hl{{background:linear-gradient(177deg,transparent 10%,#7CF59A 10%,#7CF59A 92%,transparent 92%);padding:0 .1em;border-radius:3px}}
.meta{{display:flex;justify-content:space-between;align-items:center;font-size:21px;font-weight:700;color:#4a4552;padding-bottom:8px}}
.domain{{font-weight:800;color:#2B63E8}}
</style></head><body>
<div class="patch"></div>
<div class="card-wrap">
  <div class="tab"></div>
  <div class="tape"></div>
  <div class="card">
    <div>
      <span class="tag">Essay</span>
      <h1>{title_main} <span class="hl">{title_hl}</span></h1>
    </div>
    <div class="meta">
      <span>Praise Oluwafisayo Omosanya</span>
      <span class="domain">fysaio.github.io</span>
    </div>
  </div>
</div>
<div class="strip"><span>TECHNOLOGY  /  POLICY  /  SYSTEMS  /  AFRICA</span><span>fysaio.github.io</span></div>
<div class="grain"></div>
</body></html>"""


def render(html: str, out_path: Path) -> None:
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as tmp:
        tmp.write(html)
        tmp_path = Path(tmp.name)
    try:
        subprocess.run(
            [
                CHROME,
                "--headless=new",
                "--disable-gpu",
                "--window-size=1200,630",
                "--virtual-time-budget=2500",
                f"--screenshot={out_path}",
                tmp_path.as_uri(),
            ],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        im = Image.open(out_path)
        if im.size != (1200, 630):
            im = im.resize((1200, 630), Image.Resampling.LANCZOS)
        im.save(out_path, optimize=True)
        print(f"{out_path.name}: {im.size}, {out_path.stat().st_size} bytes")
    finally:
        tmp_path.unlink(missing_ok=True)


if __name__ == "__main__":
    render(HOME_HTML, OUT_DIR / "site-2026-12.png")
    render(essay_html("Leaders Set", "the Price"), OUT_DIR / "leaders-set-the-price.png")
    render(essay_html("Who Gets to Interpret", "a People?"), OUT_DIR / "who-gets-to-interpret-a-people.png")
