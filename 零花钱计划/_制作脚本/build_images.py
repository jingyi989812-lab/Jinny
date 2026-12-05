"""生成商品封面、缩略图、小红书宣传图和两张样张图。
运行：node 需要可用的 playwright（本环境已预装）。 python3 build_images.py
"""
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "03_商品页与宣传" / "图片"
BUILD = Path(__file__).resolve().parent / "_imgbuild"

BASE_CSS = """
* { box-sizing: border-box; margin: 0; padding: 0; }
body { font-family: "WenQuanYi Zen Hei", sans-serif; }
.teal { background: #1F5F5B; color: #fff; }
.cream { background: #FBF7F0; color: #1d2b2a; }
.coral { color: #E8735A; }
.tag { display: inline-block; background: #E8735A; color: #fff; border-radius: 999px; padding: 0.35em 1em; }
.pill { display: inline-block; border: 2px solid #F6E7C8; color: #F6E7C8; border-radius: 999px; padding: 0.3em 0.9em; margin: 0 0.4em 0.4em 0; }
"""

PAGES = {
    "封面_1280x720.png": (1280, 720, """
<div class="teal" style="width:1280px;height:720px;padding:70px 80px;position:relative;overflow:hidden;">
  <div style="position:absolute;right:-120px;top:-120px;width:520px;height:520px;border-radius:50%;background:#2A7A74;"></div>
  <div style="position:absolute;right:90px;bottom:70px;width:300px;height:380px;background:#FBF7F0;border-radius:18px;transform:rotate(4deg);box-shadow:0 20px 40px rgba(0,0,0,.25);padding:28px;color:#1d2b2a;font-size:17px;line-height:1.75;">
    <div style="color:#1F5F5B;font-size:20px;margin-bottom:10px;">01 新品上市 · FB</div>
    【产品名】今天正式上架了！<br>这次我们前后试了【次数】个版本，主要在调【一个细节】……<br><span style="color:#E8735A;">上新这【天数】天，【优惠】。</span>
  </div>
  <div class="tag" style="font-size:22px;position:relative;">马来西亚版 · 中英双语</div>
  <div style="font-size:84px;margin-top:34px;letter-spacing:2px;position:relative;">小店促销<br>文案填空包</div>
  <div style="font-size:26px;margin-top:26px;color:#F6E7C8;position:relative;">FB / IG · 小红书 · WhatsApp · English</div>
  <div style="position:absolute;left:80px;bottom:64px;font-size:21px;width:720px;">
    <span class="pill">20 个场景</span><span class="pill">80 条模板</span><span class="pill">40 句开头</span><span class="pill">6 段短视频脚本</span><br>
    <span class="pill">Excel 策划复盘表</span><span class="pill">2027 节日日历</span>
  </div>
</div>"""),

    "缩略图_600x600.png": (600, 600, """
<div class="teal" style="width:600px;height:600px;padding:56px 54px;position:relative;overflow:hidden;">
  <div style="position:absolute;right:-90px;bottom:-90px;width:330px;height:330px;border-radius:50%;background:#2A7A74;"></div>
  <div class="tag" style="font-size:20px;position:relative;">马来西亚版</div>
  <div style="font-size:62px;margin-top:34px;line-height:1.25;position:relative;">小店促销<br>文案填空包</div>
  <div style="font-size:22px;margin-top:26px;color:#F6E7C8;position:relative;">FB / IG · 小红书 · WhatsApp · EN</div>
  <div style="position:absolute;left:54px;bottom:52px;font-size:28px;">20 场景 · <span style="color:#F6B39F;">80 条模板</span></div>
</div>"""),

    "小红书_1080x1440.png": (1080, 1440, """
<div class="cream" style="width:1080px;height:1440px;padding:90px 80px;position:relative;">
  <div class="tag" style="font-size:34px;">开店的朋友看过来</div>
  <div style="font-size:92px;color:#1F5F5B;margin-top:56px;line-height:1.3;">每次做活动<br>都不知道写什么？</div>
  <div style="font-size:40px;margin-top:44px;line-height:1.7;color:#3b4a48;">
    上新、打折、休息通知、节日预订……<br>20 个常见场景，照着填空就能发。
  </div>
  <div style="margin-top:60px;background:#fff;border-left:10px solid #E8735A;border-radius:0 24px 24px 0;padding:40px 44px;font-size:36px;line-height:1.8;box-shadow:0 10px 30px rgba(0,0,0,.06);">
    <div style="color:#1F5F5B;margin-bottom:12px;">示例 · 15 营业时间调整</div>
    营业时间通知：<br>【日期】—【日期】休息。<br>【日期】开始恢复正常。<br>需要提前订的，【日期】前联系我们。
  </div>
  <div style="position:absolute;left:80px;right:80px;bottom:90px;font-size:38px;color:#1F5F5B;line-height:1.7;">
    FB / IG · 小红书 · WhatsApp · English<br><span class="coral">中英双语 · 附 Excel 策划复盘表</span>
  </div>
</div>"""),

    "样张_目录_1280x720.png": (1280, 720, """
<div class="cream" style="width:1280px;height:720px;padding:56px 70px;">
  <div style="font-size:40px;color:#1F5F5B;">里面有什么</div>
  <div style="display:flex;gap:50px;margin-top:30px;">
    <div style="flex:1.25;font-size:25px;line-height:1.85;columns:2;column-gap:30px;">
      01 新品上市<br>02 限时折扣<br>03 满减 / 满送<br>04 第二件半价 / 套餐<br>05 会员日<br>06 老顾客回访<br>07 新顾客首单<br>08 顾客照片征集<br>09 拼单 / 团购<br>10 预购 / 预订<br>
      11 补货 / 到货通知<br>12 清货 / 换季<br>13 节日活动<br>14 开业 / 周年庆<br>15 休息 / 营业时间<br>16 价格调整说明<br>17 招募体验 / 试吃<br>18 打卡 / 照片评选<br>19 幕后日常<br>20 活动结束倒计时
    </div>
    <div style="flex:1;font-size:25px;line-height:1.75;">
      <div style="background:#1F5F5B;color:#fff;border-radius:16px;padding:24px 28px;">
        每个场景 4 个版本：<br><span style="color:#F6E7C8;">FB / IG · 小红书 · WhatsApp · English</span>
      </div>
      <div style="margin-top:22px;">+ 40 句开头（中 30 · 英 10）<br>+ 6 段短视频口播脚本<br>+ 马来西亚全年活动日历 + 2027 日期<br>+ 5 个行业填写示例<br>+ 发布前自查 + 马来西亚合规提醒<br>+ Excel 策划 / 内容日历 / 复盘表</div>
    </div>
  </div>
</div>"""),

    "样张_模板_1280x720.png": (1280, 720, """
<div class="cream" style="width:1280px;height:720px;padding:48px 60px;">
  <div style="font-size:34px;color:#1F5F5B;">样张 · 02 限时折扣（同一个活动，4 种写法）</div>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:26px;margin-top:30px;font-size:22px;line-height:1.85;">
    <div style="background:#fff;border-left:6px solid #E8735A;border-radius:0 12px 12px 0;padding:18px 22px;">
      <div style="color:#1F5F5B;margin-bottom:6px;">FB / IG 贴文</div>
      【开始日期】到【结束日期】，【商品 / 全店】【折扣】。<br>为什么打折？【真实原因】。<br>时间一到就恢复正常价，不延期。</div>
    <div style="background:#fff;border-left:6px solid #E8735A;border-radius:0 12px 12px 0;padding:18px 22px;">
      <div style="color:#1F5F5B;margin-bottom:6px;">小红书</div>
      标题：【区域】【品类】小店限时【折扣】｜【日期】截止<br>这次打折原因很简单：【原因】。<br>不用领券，结账时直接按【折扣】算。</div>
    <div style="background:#fff;border-left:6px solid #E8735A;border-radius:0 12px 12px 0;padding:18px 22px;">
      <div style="color:#1F5F5B;margin-bottom:6px;">WhatsApp</div>
      限时【折扣】，【结束日期】【时间】截止。<br>参加：【商品范围】<br>有问题直接回复我。</div>
    <div style="background:#fff;border-left:6px solid #E8735A;border-radius:0 12px 12px 0;padding:18px 22px;">
      <div style="color:#1F5F5B;margin-bottom:6px;">English</div>
      [X]% off [items], [start] – [end date].<br>Why? [Real reason].<br>Prices go back to normal after [end date].</div>
  </div>
</div>"""),
}


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    BUILD.mkdir(exist_ok=True)
    jobs = []
    for name, (w, h, body) in PAGES.items():
        html = BUILD / (name.replace(".png", ".html"))
        html.write_text(f"<!doctype html><html><head><meta charset='utf-8'><style>{BASE_CSS}</style></head>"
                        f"<body>{body}</body></html>", encoding="utf-8")
        jobs.append((str(html), str(OUT / name), w, h))
    js_jobs = ",".join(f"['{a}','{b}',{w},{h}]" for a, b, w, h in jobs)
    script = f"""
const {{ chromium }} = require('playwright');
(async () => {{
  const b = await chromium.launch();
  for (const [src, dst, w, h] of [{js_jobs}]) {{
    const p = await b.newPage({{ viewport: {{ width: w, height: h }}, deviceScaleFactor: 1 }});
    await p.goto('file://' + src);
    await p.screenshot({{ path: dst, clip: {{ x: 0, y: 0, width: w, height: h }} }});
    await p.close();
  }}
  await b.close();
}})();
"""
    js = BUILD / "shot.js"
    js.write_text(script, encoding="utf-8")
    subprocess.run(["node", str(js)], check=True)
    for f in sorted(OUT.glob("*.png")):
        print(f)
    for f in BUILD.iterdir():
        f.unlink()
    BUILD.rmdir()


if __name__ == "__main__":
    main()
