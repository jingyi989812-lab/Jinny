"""生成小红书 / IG 起步包图片（1080x1440）和头像。运行：python3 build_xhs.py"""
import subprocess
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "03_商品页与宣传" / "图片" / "小红书起步包"
BUILD = Path(__file__).resolve().parent / "_xhsbuild"
CSS = """*{box-sizing:border-box;margin:0;padding:0}
body{font-family:"WenQuanYi Zen Hei",sans-serif}
.page{width:1080px;height:1440px;background:#FBF7F0;padding:90px 80px;position:relative;color:#1d2b2a}
.tag{display:inline-block;background:#E8735A;color:#fff;border-radius:999px;padding:12px 30px;font-size:34px}
h1{font-size:86px;color:#1F5F5B;line-height:1.28;margin-top:44px;font-weight:normal}
.card{background:#fff;border-left:10px solid #E8735A;border-radius:0 22px 22px 0;padding:30px 38px;margin-top:30px;font-size:33px;line-height:1.7;box-shadow:0 8px 24px rgba(0,0,0,.05)}
.card b{color:#1F5F5B;font-weight:normal;display:block;margin-bottom:6px}
.foot{position:absolute;left:80px;right:80px;bottom:70px;font-size:30px;color:#6b7775}
ol{font-size:38px;line-height:1.95;margin-top:40px;padding-left:56px}
.chk{font-size:40px;line-height:2.05;margin-top:40px}
"""
FOOT = '<div class="foot">收藏起来，下次直接用 · 把【】换成你自己的内容</div>'
PAGES = {
    "02_休息通知.png": f"""<div class="page"><div class="tag">新年前先存</div>
<h1>3 条休息通知模板<br>复制就能用</h1>
<div class="card"><b>FB / IG</b>营业时间通知：【日期】—【日期】休息。<br>【日期】开始恢复正常。需要提前订的，【日期】前联系我们。</div>
<div class="card"><b>WhatsApp</b>通知：【日期】休息，【日期】恢复营业。<br>休息期间可能比较慢回复。</div>
<div class="card"><b>English</b>Opening hours update: closed from [date] to [date]. Back to normal on [date].</div>{FOOT}</div>""",
    "03_新年预订.png": f"""<div class="page"><div class="tag">农历新年</div>
<h1>年饼 / 礼盒预订<br>文案照着填</h1>
<div class="card"><b>FB / IG</b>【节日】的【产品】开放预订了。<br>因为是【每天现做 / 小批量】，每天只做【数量】份，订满就停。<br>预订方式：【方式】。【日期】前可以改期或取消。</div>
<div class="card"><b>WhatsApp 接龙</b>【产品】开放预订，每天限【数量】份。<br>格式：名字 + 口味 + 取货日期<br>1.<br>2.</div>{FOOT}</div>""",
    "04_十句开头.png": f"""<div class="page"><div class="tag">不知道第一句写什么</div>
<h1>10 句小店文案开头</h1>
<ol><li>【价格】在【区域】可以买到什么？</li><li>这个星期先卖完的，不是招牌，是【产品】。</li>
<li>如果你只来一次【店名】，可以点这个。</li><li>先说缺点：【缺点】。再说为什么值得试。</li>
<li>很多人不知道，【产品】其实可以【用法】。</li><li>被问最多次的问题是：【问题】</li>
<li>今天的【产品】，比平时多了一道工序。</li><li>这款不推荐【人群】买，原因是【原因】。</li>
<li>很多人问能不能【需求】，现在可以了。</li><li>【日期】之前，有件事想先跟大家说。</li></ol>{FOOT}</div>""",
    "05_四种写法.png": f"""<div class="page"><div class="tag">同一个活动</div>
<h1>限时折扣<br>4 个平台 4 种写法</h1>
<div class="card"><b>FB / IG：像跟熟客聊天</b>【日期】到【日期】，全店【折扣】。为什么打折？【真实原因】。</div>
<div class="card"><b>小红书：要有标题和有用信息</b>标题：【区域】【品类】小店限时【折扣】｜【日期】截止</div>
<div class="card"><b>WhatsApp：短，看完就能下单</b>限时【折扣】，【日期】截止。参加：【商品范围】</div>
<div class="card"><b>English</b>[X]% off [items], [start] – [end date]. Why? [Real reason].</div></div>""",
    "06_发文自查.png": f"""<div class="page"><div class="tag">发之前看一眼</div>
<h1>发文前<br>30 秒自查清单</h1>
<div class="chk">☐ 【】都换好了吗？<br>☐ 日期、星期、价格、地址对吗？<br>☐ 优惠规则一句话讲得清楚吗？<br>☐ 截止时间写了吗？<br>☐ "原价"是真的卖过的价格吗？<br>☐ 有没有写证明不了的"第一""最好"？<br>☐ 用顾客照片前问过对方了吗？</div>{FOOT}</div>""",
    "头像_400x400.png": """<div style="width:400px;height:400px;background:#1F5F5B;display:flex;align-items:center;justify-content:center;flex-direction:column;color:#fff">
<div style="font-size:92px;line-height:1.15;text-align:center">文案<br>小抄</div>
<div style="margin-top:14px;width:120px;height:8px;border-radius:4px;background:#E8735A"></div></div>""",
}


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    BUILD.mkdir(exist_ok=True)
    jobs = []
    for name, body in PAGES.items():
        w, h = (400, 400) if name.startswith("头像") else (1080, 1440)
        html = BUILD / name.replace(".png", ".html")
        html.write_text(f"<!doctype html><meta charset='utf-8'><style>{CSS}</style>{body}", encoding="utf-8")
        jobs.append(f"['{html}','{OUT / name}',{w},{h}]")
    js = BUILD / "shot.js"
    js.write_text("""const { chromium } = require('playwright');
(async () => { const b = await chromium.launch();
  for (const [s, d, w, h] of [%s]) { const p = await b.newPage({ viewport: { width: w, height: h } });
    await p.goto('file://' + s); await p.screenshot({ path: d }); await p.close(); }
  await b.close(); })();""" % ",".join(jobs), encoding="utf-8")
    subprocess.run(["node", str(js)], check=True)
    for f in BUILD.iterdir():
        f.unlink()
    BUILD.rmdir()
    print("\n".join(str(p) for p in sorted(OUT.glob("*.png"))))


if __name__ == "__main__":
    main()
