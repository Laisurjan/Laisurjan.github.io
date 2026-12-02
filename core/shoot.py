# -*- coding: utf-8 -*-
"""抓每件公開作品的首頁截圖到 core/shots/<id>.jpg（960×600）。
用法：python -X utf8 core/shoot.py [id ...]；不帶參數抓全部。"""
import json, sys, pathlib, time
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "core" / "shots"; OUT.mkdir(exist_ok=True)
data = json.load(open(ROOT / "data" / "projects.json", encoding="utf8"))
works = [p for p in data["projects"] if p["public"] and p["status"] == "live"]
only = set(sys.argv[1:])
if only: works = [w for w in works if w["id"] in only]

with sync_playwright() as pw:
    b = pw.chromium.launch()
    ctx = b.new_context(viewport={"width": 1280, "height": 800}, device_scale_factor=0.75, locale="zh-TW")
    for w in works:
        page = ctx.new_page()
        try:
            page.goto(w["url"], wait_until="domcontentloaded", timeout=45000)
            try: page.wait_for_load_state("networkidle", timeout=15000)
            except Exception: pass
            time.sleep(2.5)
            page.screenshot(path=str(OUT / f"{w['id']}.jpg"), type="jpeg", quality=68)
            print("ok ", w["id"], (OUT / f"{w['id']}.jpg").stat().st_size // 1024, "KB")
        except Exception as e:
            print("ERR", w["id"], str(e)[:100])
        finally:
            page.close()
    b.close()
