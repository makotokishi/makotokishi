#!/usr/bin/env python3
"""Builds the lower pages of the AIR STAGE prototype into preview_page/."""
import os, html
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
T = lambda s: f'<i class="tbd">{s}</i>'   # a value that still has to be supplied

NAV = [('ABOUT', 'about.html', 'about'), ('SOLUTIONS', 'solutions.html', 'solutions'), ('SCHOOL', 'school/index.html', 'school'),
       ('PRODUCTS', 'products.html', 'products'), ('NEWS', 'news.html', 'news'), ('RECRUIT', 'recruit.html', 'recruit'), ('CONTACT', 'contact.html', 'contact')]

def lines(*parts):
    return ''.join(f'<span class="line"><span>{p}</span></span>' for p in parts)

def page(fname, title, sec, body, desc):
    cur = ' aria-current="page"'
    nav = ''.join(f'<a href="{h}"{cur if k == sec else ""}>{n}</a>' for n, h, k in NAV)
    mnav = ''.join(f'<a href="{h}">{n.title()}</a>' for n, h, k in NAV)
    doc = f'''<!doctype html>
<html lang="ja" class="js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}｜エアステージ株式会社</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@200;300;600;700&family=Noto+Sans+JP:wght@400;500&family=Zen+Old+Mincho:wght@500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/sub.css">
</head>
<body>
<div id="curtain" aria-hidden="true"><span>AIR STAGE</span></div>
<header id="hdr">
<a class="logo" href="index.html"><strong>AIR STAGE</strong><span class="min">エアステージ株式会社</span></a>
<nav aria-label="主要ナビゲーション">{nav}</nav>
<button class="menu-btn" type="button" aria-label="メニューを開く" aria-expanded="false" aria-controls="menu"><i></i><i></i></button>
</header>
<div id="menu" aria-hidden="true">
<button class="close" type="button" aria-label="メニューを閉じる"></button>
<nav aria-label="メニュー"><a href="index.html">Top</a>{mnav}</nav>
<p class="sub">エアステージ株式会社</p>
</div>
<main id="top">
{body}
</main>
{FOOTER}
<script src="js/gsap.min.js"></script>
<script src="js/ScrollTrigger.min.js"></script>
<script src="js/lenis.min.js"></script>
<script src="js/sub.js"></script>
</body>
</html>
'''
    open(os.path.join(OUT, fname), 'w').write(doc)

FOOTER = '''<footer>
<div class="wrap">
<div class="cols">
<div><strong style="font:700 20px Inter,sans-serif;letter-spacing:.28em">AIR STAGE</strong><p style="color:#333">エアステージ株式会社<br>〒169-0075 東京都新宿区高田馬場2丁目14-5<br>第1いさみやビル5F</p></div>
<div><p class="cap" style="font-size:11px;margin-bottom:8px">COMPANY</p><a href="about.html">私たちについて</a><a href="company.html">会社概要</a><a href="news.html">お知らせ</a><a href="recruit.html">採用情報</a></div>
<div><p class="cap" style="font-size:11px;margin-bottom:8px">BUSINESS</p><a href="solutions.html">法人向けソリューション</a><a href="school/index.html">AIスクール</a><a href="products.html">プロダクト</a><a href="contact.html">お問い合わせ</a></div>
<div><p class="cap" style="font-size:11px;margin-bottom:8px">POLICY</p><a href="security-policy.html">情報セキュリティ方針</a><a href="privacy.html">個人情報の取扱い</a><a href="dx.html">DX推進の取り組み</a></div>
</div>
<div class="bottom"><p style="font-family:Inter,sans-serif;letter-spacing:.1em">© AIR STAGE CO., LTD.</p><a href="#top" class="cap" style="font-size:11px">PAGE TOP ↑</a></div>
</div>
</footer>'''

def crumbs(*items):
    li = '<li><a href="index.html">TOP</a></li>'
    for i, it in enumerate(items):
        li += f'<li><a href="{it[1]}">{it[0]}</a></li>' if isinstance(it, tuple) else f'<li aria-current="page">{it}</li>'
    return f'<nav aria-label="パンくずリスト" data-i><ol class="crumbs">{li}</ol></nav>'

def hero(cap, h1parts, lead, crumb, vlabel='', extra=''):
    fs = min(84, (300 + 90 * len(h1parts)) / (0.72 * max(len(vlabel), 1)))   # keep the label inside the hero
    v = f'<p class="vlabel" aria-hidden="true" style="font-size:min(5.4vw,{fs:.0f}px)">{vlabel}</p>' if vlabel else ''
    return f'''<section class="ph">
<div class="wrap">
{v}{crumb}
<p class="cap" data-i>{cap}</p>
<h1 class="min">{lines(*h1parts)}</h1>
<p class="lead" data-i>{lead}</p>{extra}
</div>
</section>'''

def head(cap, h2parts, p='', tag='h2'):
    pp = f'<p data-r>{p}</p>' if p else ''
    return f'<div class="head"><div><p class="cap" data-r>{cap}</p><{tag} class="min">{lines(*h2parts)}</{tag}></div>{pp}</div>'

def cta(h, p, label='Contact', href='contact.html'):
    return f'''<section class="cta">
<div class="wrap">
<div><p class="cap" style="color:#9aa3ae" data-r>CONTACT</p><h2 class="min" style="margin-top:20px">{lines(*h)}</h2><p data-r>{p}</p></div>
<a class="big" href="{href}">{label} <span aria-hidden="true">→</span></a>
</div>
</section>'''

def marquee(words, dark=False):
    return f'<div class="marquee{" dark" if dark else ""}" aria-hidden="true"><div class="tr">{"".join(f"<span>{w}</span>" for w in words)}</div></div>'

# ---------------------------------------------------------------- data
SOL = [
 dict(id='infrastructure', no='01', en='INFRASTRUCTURE', name='インフラ', img='img/sol_infra.jpg', alt='データセンターのサーバーラックと配線',
      tagline='止まらない基盤を、<br>設計から運用まで。',
      lead='クラウド・オンプレミス・ネットワーク・Microsoft 365。上流設計から構築、運用・保守までを一貫して担います。',
      tags=['クラウド移行・設計', 'ネットワーク構築', 'Microsoft 365 導入・運用', '運用・保守'],
      probs=[('老朽化したサーバーを移行したい', '保守切れが迫っているが、移行先や手順を決めきれない。'), ('情シスの手が足りない', '少人数で日々の運用に追われ、改善に手が回らない。'), ('ネットワークが遅い・不安定', '拠点やテレワークが増え、構成が場当たり的になっている。')],
      svcs=[('クラウド移行・設計', '主要なクラウドへの移行計画から構築まで。'), ('ネットワーク構築', '拠点間・テレワーク環境の設計と構築。'), ('Microsoft 365 導入・運用', '導入、移行、権限設計、運用ルールづくり。'), ('サーバー構築', 'オンプレミス・仮想基盤の構築。'), ('運用・保守', '監視、障害対応、定期メンテナンス。'), ('情シス支援', '日々の問い合わせ対応から改善提案まで。')],
      build='構築・移行', tech=['Microsoft 365', T('クラウド名'), T('クラウド名'), T('ネットワーク機器'), T('仮想化基盤'), T('資格名'), T('資格名')]),
 dict(id='development', no='02', en='DEVELOPMENT', name='システム開発', img='img/sol_dev.jpg', alt='コードが表示されたノートパソコン',
      tagline='要件の整理から、<br>つくって育てるまで。',
      lead='業務システム、Web、モバイル、AI組み込み型アプリケーションを、要件整理から保守まで。',
      tags=['業務システム開発', 'Web・モバイルアプリ', '既存システムの改修', '保守・運用'],
      probs=[('Excelや紙の業務が限界', '属人化した手作業が増え、ミスや確認の手間が膨らんでいる。'), ('古いシステムを直せる人がいない', 'つくった担当者が不在で、改修のたびに時間と費用がかかる。'), ('何から頼めばいいかわからない', '要件がまとまらず、発注先も進め方も決められない。')],
      svcs=[('業務システム開発', '現場の流れに合わせた業務システムを。'), ('Web・モバイルアプリ', '社内向けからお客様向けまで。'), ('既存システムの改修・移行', '古い仕組みを読み解き、安全に置き換え。'), ('AI組み込み型アプリケーション', '生成AIを機能として組み込む。'), ('UI・UX設計', '使われる画面を、利用者と一緒に。'), ('保守・運用', 'リリース後の改善と安定運用。')],
      build='開発・テスト', tech=[T('言語名'), T('フレームワーク名'), T('クラウド名'), T('データベース名'), T('資格名')]),
 dict(id='ai-integration', no='03', en='AI INTEGRATION', name='AIインテグレーション', img='img/sol_ai.jpg', alt='暗い部屋で光るノートパソコン',
      tagline='PoCで終わらせず、<br>業務に根づかせる。',
      lead='生成AI・RAG・AIエージェントを、PoCで終わらせず業務プロセスに組み込みます。',
      tags=['AI活用の企画・PoC', '社内データ検索（RAG）', 'AIエージェント開発', '社内教育・定着支援'],
      probs=[('生成AIを試したが、業務で使われない', '検証で止まり、現場の仕事が変わらない。'), ('社内の資料が探せない', 'マニュアルや過去の資料が散らばり、同じ質問が何度も来る。'), ('AIのリスク管理が不安', '情報漏えいや誤った回答を、どう防げばいいかわからない。')],
      svcs=[('AI活用の企画・PoC', '効果の出る業務を見極めて小さく試す。'), ('社内データ検索（RAG）', '社内の資料に基づいて答えるAI。'), ('AIエージェント開発', '複数の作業をAIに任せる仕組み。'), ('業務プロセスへの組み込み', '既存のシステムや手順とつなぐ。'), ('利用ルール・ガバナンス', '安全に使うためのルールと仕組み。'), ('社内教育・定着支援', '使い続けられる状態まで伴走。')],
      build='PoC・導入', tech=[T('AIモデル名'), T('クラウド名'), T('ツール名'), T('資格名')]),
 dict(id='soc', no='04', en='SECURITY OPERATION CENTER', name='SOC運用', img='img/sol_soc.jpg', alt='光る回路のパターン',
      tagline='見つけて、止めて、<br>元に戻すまで。',
      lead='ログ監視、相関分析、初動対応から復旧まで。事業を止めないセキュリティ運用を。',
      tags=['ログ監視・相関分析', 'インシデント初動対応', '復旧支援', 'セキュリティ運用設計'],
      probs=[('アラートが多すぎて見きれない', '監視ツールは入れたが、誰が判断して動くのか決まっていない。'), ('時間外の異常に気づけない', '担当者が少なく、夜間や休日の対応が不安。'), ('事故のときの手順がない', '初動の判断や関係先への連絡が、その場任せになっている。')],
      svcs=[('ログ監視・相関分析', '複数のログを突き合わせて兆候を捉える。'), ('インシデント初動対応', '影響を広げないための最初の一手。'), ('復旧支援', '原因の特定から業務の再開まで。'), ('脆弱性情報の通知', '関係する情報を選んでお知らせ。'), ('セキュリティ運用設計', '体制・手順・連絡経路をつくる。'), ('定期レポート・改善提案', '傾向を見える化し、次の対策へ。')],
      build='監視開始', tech=[T('製品名'), T('製品名'), T('資格名'), 'ISO/IEC 27001']),
]

# ---------------------------------------------------------------- solutions
def solutions_index():
    items = ''.join(f'''<a class="item" href="solutions-{s['id']}.html" data-img="{s['img']}"><span class="no">{s['no']}</span><span class="nm"><span class="cap">{s['en']}</span><span class="min">{s['name']}</span></span><span class="ds">{s['lead']}</span><span class="ar" aria-hidden="true">→</span><span class="tg">{''.join(f'<span>{t}</span>' for t in s['tags'])}</span></a>''' for s in SOL)
    steps = [('ご相談', '課題や現状をお聞きします。要件が固まっていなくても構いません。'), ('ご提案', '範囲・体制・費用を具体的にご提案します。'), ('設計・構築', '4領域の担当が連携して進めます。'), ('運用・改善', '公開後も伴走し、改善を続けます。')]
    st = ''.join(f'<div class="step"><b>{i+1:02d}</b><h3 class="min">{a}</h3><p>{b}</p></div>' for i, (a, b) in enumerate(steps))
    body = f'''{hero('SOLUTIONS', ['基盤から、', 'AIと守りまで。'], 'インフラ・開発・AI・セキュリティの4つの領域を、ひとつのチームで。ベンダーをまたぐ調整の手間をなくし、障害時も全体を見渡して動きます。', crumbs('法人向けソリューション'), 'SOLUTIONS')}
<div class="wide"><img src="img/sol_hero.jpg" alt="空に向かって伸びる高層ビル群"></div>
<section class="sec">
<div class="wrap">
{head('4 DOMAINS', ['4つの領域'], '気になる領域を選んでください。どの領域の相談かわからない場合も、窓口がまとめてお受けします。')}
<div class="list" data-peek>{items}</div>
</div>
</section>
{marquee(['INFRASTRUCTURE', 'DEVELOPMENT', 'AI INTEGRATION', 'SECURITY OPERATION'])}
<section class="sec paper">
<div class="wrap row">
<div class="txt">
<p class="cap" data-r>ONE STOP</p>
<h2 class="min">{lines('4つの領域を、', 'ひとつの窓口で。')}</h2>
<p class="body" data-r>インフラだけ、開発だけの会社に分けて発注すると、障害時に「どこの問題か」の切り分けに時間がかかります。エアステージは4領域を横断するので、原因の特定から復旧まで一気通貫で対応できます。</p>
<a class="more" href="about.html" data-r>Why AIR STAGE <span aria-hidden="true">→</span></a>
</div>
<div class="pic"><img src="img/dc.jpg" alt="サーバールームでタブレットを確認する二人"></div>
</div>
</section>
<section class="sec">
<div class="wrap">
{head('PROCESS', ['ご相談から運用まで'])}
<div class="steps" style="--n:4">{st}</div>
</div>
</section>
{cta(['まずは、課題を', 'お聞かせください。'], '要件が固まっていない段階でも構いません。どの領域の相談かわからない場合も、窓口がまとめてお受けします。')}'''
    page('solutions.html', '法人向けソリューション', 'solutions', body, '法人向けソリューション一覧。インフラ・システム開発・AIインテグレーション・SOC運用の4領域。')

def solution_detail(s):
    pr = ''.join(f'<div class="prob" data-r><h3 class="min">{a}</h3><p>{b}</p></div>' for a, b in s['probs'])
    sv = ''.join(f'<div><i>{i+1:02d}</i><h3 class="min">{a}</h3><p>{b}</p></div>' for i, (a, b) in enumerate(s['svcs']))
    ds = [('ヒアリング', '課題と目標、現在の体制をお聞きします。'), ('現状調査', '構成や運用の実態を調べ、課題を整理します。'), ('設計・お見積り', '範囲・体制・費用を具体的にご提案します。'), (s['build'], '業務を止めない手順で進めます。'), ('運用・改善', '公開後も状況を見ながら改善を続けます。')]
    st = ''.join(f'<div class="step"><b>{i+1:02d}</b><h3 class="min">{a}</h3><p>{b}</p></div>' for i, (a, b) in enumerate(ds))
    tech = ''.join(f'<span>{t}</span>' for t in s['tech'])
    faqs = [('どのくらいの規模から相談できますか？', T('回答')), ('一部の作業だけ依頼できますか？', T('回答')), ('既存の業者と並行して依頼できますか？', T('回答'))]
    fq = ''.join(f'<details><summary><b>Q{i+1}</b><span>{q}</span><i aria-hidden="true"></i></summary><p class="a">{a}</p></details>' for i, (q, a) in enumerate(faqs))
    others = ''.join(f'''<a class="item" href="solutions-{o['id']}.html" data-img="{o['img']}"><span class="no">{o['no']}</span><span class="nm"><span class="cap">{o['en']}</span><span class="min">{o['name']}</span></span><span class="ds">{o['lead']}</span><span class="ar" aria-hidden="true">→</span></a>''' for o in SOL if o is not s)
    body = f'''<section class="ph split">
<div class="wrap">
<div class="txt">
{crumbs(('法人向けソリューション', 'solutions.html'), s['name'])}
<p class="cap" data-i>{s['no']} — {s['en']}</p>
<h1 class="min">{lines(s['name'])}</h1>
<p class="tagline min" data-i>{s['tagline']}</p>
<p class="lead" data-i>{s['lead']}</p>
<a class="btn" href="contact.html?area={s['id']}" data-i>この領域について相談する <span aria-hidden="true">→</span></a>
</div>
<div class="im"><img src="{s['img']}" alt="{s['alt']}"></div>
</div>
</section>
<section class="sec">
<div class="wrap">
{head('PROBLEMS', ['こんな課題は', 'ありませんか'])}
<div class="probs" data-g>{pr}</div>
</div>
</section>
<section class="sec paper">
<div class="wrap">
{head('SERVICES', ['提供サービス'], 'ご依頼の範囲は、一部の作業だけでも、まるごとでも。状況に合わせて組み合わせます。')}
<div class="svc">{sv}</div>
</div>
</section>
{marquee([s['en'], s['name'], s['en'], s['name']])}
<section class="sec">
<div class="wrap">
{head('PROCESS', ['進め方'])}
<div class="steps" style="--n:5">{st}</div>
</div>
</section>
<section class="sec night">
<div class="wrap row">
<div class="txt">
<p class="cap" data-r>TECHNOLOGY</p>
<h2 class="min">{lines('対応技術・資格')}</h2>
<div class="chips" data-r>{tech}</div>
<p class="body" data-r>実績のある技術と、保有している資格だけを掲載しています。</p>
</div>
<div class="txt">
<p class="cap" data-r>TEAM</p>
<h2 class="min">{lines('窓口から運用まで、', '同じチームで。')}</h2>
<p class="body" data-r>専任の窓口が、設計・構築・運用の担当とつながっています。ほかの領域が関わる場合も、窓口を変えずにご相談いただけます。</p>
</div>
</div>
</section>
<section class="sec">
<div class="wrap narrow">
{head('FAQ', ['よくある質問'])}
<div class="faq">{fq}</div>
</div>
</section>
<section class="sec paper">
<div class="wrap">
{head('OTHER DOMAINS', ['あわせて任せられる領域'])}
<div class="list" data-peek>{others}</div>
</div>
</section>
{cta([f'{s["name"]}のご相談は', 'こちらから。'], f'フォームの「ご関心の領域」に、「{s["name"]}」を選んだ状態で開きます。', 'Contact', f'contact.html?area={s["id"]}')}'''
    page(f'solutions-{s["id"]}.html', s['name'], 'solutions', body, f'法人向けソリューション：{s["name"]}。{s["lead"]}')

# ---------------------------------------------------------------- about / company
def about():
    rs = [('20年を超える、長期のパートナーシップ', '構築で関係を終えず、システムのライフサイクル全体に伴走します。'), ('有資格者80%超の、技術者集団', '国家資格や上位クラウド資格を持つエンジニアが設計を担います。'), ('四つの領域を横断する、ワンストップ体制', 'ベンダー間の壁をなくし、障害時も全体を見渡して動きます。'), ('自社サービスで、技術を実証', 'AIを使った自社プロダクトで得た知見を、お客様に還元しています。')]
    rh = ''.join(f'<div class="reason"><b>{i+1:02d}</b><div><h3 class="min">{a}</h3><p>{b}</p></div></div>' for i, (a, b) in enumerate(rs))
    body = f'''{hero('ABOUT US', ['分断しない。押し付けない。', 'ITの全体に、責任を持つ。'], 'インフラ、開発、AI、セキュリティ。2004年の創業以来、私たちは企業の重要なシステムを、領域の壁をつくらずに支えてきました。その技術と姿勢を、いまは個人の学びと暮らしにも届けています。', crumbs('私たちについて'), 'ABOUT')}
<div class="wide"><img src="img/about_wide.jpg" alt="窓から光が入るオフィスのデスク"></div>
<section class="sec">
<div class="wrap">
{head('TWO BUSINESSES', ['企業のITと、', '個人の学び・暮らし。'], '法人と個人、ふたつの事業を同じ重さで。企業の現場で鍛えた技術を、個人の毎日にも届けます。')}
<div class="tiles">
<a class="tile" href="solutions.html"><div class="im"><img src="img/business.jpg" alt="会議でディスカッションするエンジニアたち"></div><div class="meta"><span class="cap">01 — FOR BUSINESS</span></div><h3 class="min">企業のITを、一社で支えきる。</h3><p>インフラ・開発・AI・SOCの4領域で、大企業の重要なシステムを支えています。</p><span class="go">SOLUTIONS <span aria-hidden="true">→</span></span></a>
<a class="tile" href="products.html"><div class="im"><img src="img/personal.jpg" alt="手を差し伸べ合う二人の手"></div><div class="meta"><span class="cap">02 — FOR PERSONAL</span></div><h3 class="min">学びと暮らしに、テクノロジーの手触りを。</h3><p>現役エンジニアが教えるAIスクールと、家族の毎日をつなぐ自社サービスを展開しています。</p><span class="go">PRODUCTS <span aria-hidden="true">→</span></span></a>
</div>
</div>
</section>
<section class="sec paper">
<div class="wrap">
{head('STRENGTHS', ['選ばれ続ける、', '四つの理由'])}
<div class="reasons">{rh}</div>
</div>
</section>
<section class="sec">
<div class="wrap">
{head('NUMBERS', ['数字で見るエアステージ'], '数字はトップページと共通です。')}
<div class="nums" data-g>
<div data-r><p class="num"><span class="count" data-to="22">22</span><small>years</small></p><p>創業からの歩み</p></div>
<div data-r><p class="num"><span class="count" data-to="45">45</span><small>members</small></p><p>専門性を持つチーム</p></div>
<div data-r><p class="num"><span class="count" data-to="80">80</span><small>%+</small></p><p>有資格者の割合</p></div>
<div data-r><p class="num"><span class="count" data-to="100">100</span><small>%</small></p><p>お取引先のリピート率</p></div>
</div>
</div>
</section>
{marquee(['RELIABLE IT', 'SINCE 2004', 'AIR STAGE'])}
<section class="sec">
<div class="wrap row">
<div class="pic" style="aspect-ratio:4/5;flex:0 1 440px;background:#e4e4df"><div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center;color:#777;font-size:13px">代表の写真</div></div>
<div class="txt" style="max-width:560px">
<p class="cap" data-r>MESSAGE</p>
<h2 class="min">{lines('代表メッセージ')}</h2>
<p class="body" data-r>{T('代表メッセージの本文。400〜600字程度。会社が大切にしていること、法人と個人の両方に取り組む理由、これからの展望')}</p>
<p class="min" data-r>代表取締役　{T('氏名')}</p>
</div>
</div>
</section>
<section class="sec paper">
<div class="wrap">
<div class="list">
<a class="item" href="company.html"><span class="no">→</span><span class="nm"><span class="cap">COMPANY</span><span class="min">会社概要</span></span><span class="ds">概要・沿革・認証・アクセス</span><span class="ar" aria-hidden="true">→</span></a>
<a class="item" href="recruit.html"><span class="no">→</span><span class="nm"><span class="cap">RECRUIT</span><span class="min">採用情報</span></span><span class="ds">AIと働く時代の、インフラをつくる。</span><span class="ar" aria-hidden="true">→</span></a>
</div>
</div>
</section>'''
    page('about.html', '私たちについて', 'about', body, 'エアステージ株式会社の考え方と、法人・個人の2つの事業について。')

def company():
    prof = [('商号', 'エアステージ株式会社（AIR STAGE CO., LTD.）'), ('設立', f'2004年{T("月")}'), ('代表者', f'代表取締役　{T("氏名")}'), ('資本金', T('金額')), ('従業員数', f'{T("人数")}名（{T("年月")}現在）'),
            ('所在地', '〒169-0075 東京都新宿区高田馬場2丁目14-5 第1いさみやビル5F'), ('電話番号', T('電話番号')), ('事業内容', 'インフラ構築・運用／システム開発／AIインテグレーション／SOC運用<br>AIスクールの運営／自社Webサービスの開発・運営'), ('取引銀行', T('銀行名'))]
    pt = ''.join(f'<tr><th scope="row">{a}</th><td>{b}</td></tr>' for a, b in prof)
    hist = [(f'2004.{T("月")}', 'エアステージ株式会社を設立'), (T('年月'), T('出来事')), (T('年月'), 'ISO/IEC 27001（ISMS）認証を取得'), (T('年月'), 'AIスクールを開校'), (T('年月'), '「かぞくのひろば」を公開'), (T('年月'), '経済産業省「DX認定事業者」の認定を取得')]
    hs = ''.join(f'<li><time>{a}</time><span>{b}</span></li>' for a, b in hist)
    body = f'''{hero('COMPANY', ['会社概要'], 'エアステージ株式会社の基本情報です。', crumbs(('私たちについて', 'about.html'), '会社概要'), 'COMPANY',
        '<nav class="anchors" aria-label="ページ内リンク" data-i><a href="#c-profile">PROFILE</a><a href="#c-history">HISTORY</a><a href="#c-cert">CERTIFICATION</a><a href="#c-access">ACCESS</a></nav>')}
<div class="wide"><img src="img/company.jpg" alt="ガラス張りの会議室が並ぶオフィスの廊下"></div>
<section class="sec" id="c-profile">
<div class="wrap narrow">
{head('PROFILE', ['会社概要'])}
<table class="spec"><tbody>{pt}</tbody></table>
</div>
</section>
<section class="sec paper" id="c-history">
<div class="wrap narrow">
{head('HISTORY', ['沿革'])}
<ol class="tl">{hs}</ol>
</div>
</section>
<section class="sec" id="c-cert">
<div class="wrap">
{head('CERTIFICATION & POLICY', ['認証・方針'])}
<div class="certs" data-g>
<div class="cert" data-r><span class="logo-ph">ロゴ</span><h3 class="min">ISO/IEC 27001（ISMS）</h3><p class="body">登録番号 {T('番号')}</p></div>
<div class="cert" data-r><span class="logo-ph">ロゴ</span><h3 class="min">DX認定事業者</h3><p class="body">経済産業省</p></div>
<div class="cert" data-r><h3 class="min">方針</h3><a href="security-policy.html">情報セキュリティ方針 →</a><a href="privacy.html">個人情報の取扱い →</a><a href="dx.html">DX推進の取り組み →</a></div>
</div>
</div>
</section>
<section class="sec paper" id="c-access">
<div class="wrap row" style="align-items:stretch">
<div class="txt">
<p class="cap" data-r>ACCESS</p>
<h2 class="min">{lines('アクセス')}</h2>
<p data-r>〒169-0075<br>東京都新宿区高田馬場2丁目14-5<br>第1いさみやビル5F</p>
<p class="body" data-r>{T('最寄り駅からの道順')}</p>
<a class="more" href="https://www.google.com/maps/search/?api=1&query=%E6%9D%B1%E4%BA%AC%E9%83%BD%E6%96%B0%E5%AE%BF%E5%8C%BA%E9%AB%98%E7%94%B0%E9%A6%AC%E5%A0%B42-14-5" target="_blank" rel="noopener" data-r>Google Maps <span aria-hidden="true">↗</span></a>
</div>
<div class="map" style="flex:2 1 520px" data-r><span>AIR STAGE<br>（本番では地図を埋め込みます）</span></div>
</div>
</section>'''
    page('company.html', '会社概要', 'about', body, 'エアステージ株式会社の会社概要・沿革・認証・アクセス。')

# ---------------------------------------------------------------- products
def products():
    items = [('products-family-hiroba.html', 'img/prod_family.jpg', '夕暮れの海辺に並ぶ家族', 'NOW AVAILABLE', '個人向け', 'かぞくのひろば', '伝言板・写真・祖父母の見守りまで。家族の連絡を、ひとつのアプリに。', False),
             ('', 'img/prod_2.jpg', '電子回路基板のクローズアップ', 'COMING SOON', T('対象'), T('サービス名'), T('サービスの概要が入ります'), True),
             ('', 'img/prod_3.jpg', '夜の地球と都市の光', 'COMING SOON', T('対象'), T('サービス名'), T('サービスの概要が入ります'), True)]
    def card(h, img, alt, st, tg, n, d, soon):
        tag = 'div' if soon else 'a'
        href = '' if soon else f' href="{h}"'
        go = '<span class="go" style="color:#888">詳細ページは公開時に追加</span>' if soon else '<span class="go">VIEW <span aria-hidden="true">→</span></span>'
        return f'<{tag} class="tile{" soon" if soon else ""}"{href}><div class="im"><img src="{img}" alt="{alt}"></div><div class="meta"><span class="cap">{st}</span><span style="font-size:12px;color:#666">{tg}</span></div><h3 class="min">{n}</h3><p>{d}</p>{go}</{tag}>'
    cards = ''.join(card(*i) for i in items)
    body = f'''{hero('PRODUCTS', ['暮らしに届く、', '自社サービス。'], 'AIとクラウドの技術を、毎日の暮らしで使えるかたちに。法人向けの開発で培った技術で、私たち自身もサービスをつくっています。', crumbs('プロダクト'), 'PRODUCTS')}
<section class="sec" style="padding-top:40px">
<div class="wrap">
<div class="tiles three">{cards}</div>
</div>
</section>
{marquee(['MADE BY AIR STAGE', 'FOR EVERYDAY LIFE'])}
<section class="sec night">
<div class="wrap row">
<div class="txt">
<p class="cap" data-r>OUR APPROACH</p>
<h2 class="min">{lines('自分たちで使い、', '育てる。')}</h2>
<p class="body" data-r>{T('自社サービスづくりで大切にしていること。企画・開発・運用まで自社で行い、その知見を法人のお客様の開発にも生かしている、など')}</p>
</div>
<div class="pic"><img src="img/prod_approach.jpg" alt="ノートパソコンとスマートフォンを操作する手"></div>
</div>
</section>
{cta(['自社サービスの開発も', 'ご相談ください。'], '企画からリリース後の運用まで、私たちが自社で実践している進め方でお手伝いします。')}'''
    page('products.html', 'プロダクト', 'products', body, 'エアステージの自社サービス一覧。')

def product_detail():
    feats = [('家族専用の伝言板', T('特長の説明')), ('写真をまとめて共有', T('特長の説明')), ('離れて暮らす祖父母の見守り', T('特長の説明'))]
    ft = ''.join(f'<div class="reason"><b>{i+1:02d}</b><div><h3 class="min">{a}</h3><p>{b}</p></div></div>' for i, (a, b) in enumerate(feats))
    phone = lambda n, d: f'<div data-r style="flex:0 1 240px;aspect-ratio:9/19;border-radius:36px;border:10px solid #111;background:#e4e4df;display:flex;align-items:center;justify-content:center;color:#777;font-size:12px;margin-top:{d}px">スマホ画面{n}</div>'
    body = f'''<section class="ph split">
<div class="wrap">
<div class="txt">
{crumbs(('プロダクト', 'products.html'), 'かぞくのひろば')}
<div class="badges" data-i><span class="badge on">NOW AVAILABLE</span><span class="badge">個人向け</span></div>
<h1 class="min">{lines('かぞくのひろば')}</h1>
<p class="tagline min" data-i>家族の連絡を、<br>ひとつのアプリに。</p>
<p class="lead" data-i>伝言板・写真・祖父母の見守りまで。{T('サービスの概要、2〜3行')}</p>
<a class="btn" href="https://family-hiroba.com/" target="_blank" rel="noopener" data-i>サービスサイトへ <span aria-hidden="true">↗</span></a>
</div>
<div class="im"><img src="img/prod_family.jpg" alt="夕暮れの海辺に並ぶ家族"></div>
</div>
</section>
<section class="sec paper">
<div class="wrap">
{head('FEATURES', ['できること'])}
<div class="reasons">{ft}</div>
</div>
</section>
<section class="sec">
<div class="wrap">
{head('SCREENS', ['画面イメージ'], '実際の画面ができたら差し替えます。')}
<div data-g style="display:flex;flex-wrap:wrap;justify-content:center;gap:40px">{phone(1, 0)}{phone(2, 64)}{phone(3, 0)}</div>
</div>
</section>
<section class="sec paper">
<div class="wrap row" style="align-items:flex-start">
<div class="txt"><p class="cap" data-r>FOR</p><h2 class="min">{lines('こんな方に')}</h2><ul class="body" data-r style="list-style:disc;padding-left:1.2em"><li>{T('対象者の例')}</li><li>{T('対象者の例')}</li><li>{T('対象者の例')}</li></ul></div>
<div class="txt"><p class="cap" data-r>HOW TO USE</p><h2 class="min">{lines('ご利用について')}</h2><p class="body" data-r>料金・対応端末・お問い合わせ窓口は、サービスサイトをご覧ください。</p><a class="more" href="https://family-hiroba.com/" target="_blank" rel="noopener" data-r>family-hiroba.com <span aria-hidden="true">↗</span></a></div>
</div>
</section>
<section class="sec">
<div class="wrap">
{head('RELATED NEWS', ['関連するお知らせ'])}
<div class="nlist"><a class="nrow" href="news-detail.html"><time>{T('日付')}</time><span class="k">PRODUCT</span><span class="t">{T('お知らせのタイトル')}</span><span class="ar" aria-hidden="true">→</span></a></div>
</div>
</section>'''
    page('products-family-hiroba.html', 'かぞくのひろば', 'products', body, '自社サービス「かぞくのひろば」の紹介。')

# ---------------------------------------------------------------- news
NEWS = [('2026.11.05', 'news', 'NEWS', '経済産業省「DX認定事業者」の認定を取得しました'), ('2026.07.10', 'news', 'NEWS', 'ISO/IEC 27001（ISMS）認証を取得しました'),
        (T('日付'), 'product', 'PRODUCT', T('新サービスのリリース情報')), (T('日付'), 'school', 'SCHOOL', T('AIスクール開講のお知らせ')),
        (T('日付'), 'recruit', 'RECRUIT', T('募集開始のお知らせ')), (T('日付'), 'press', 'PRESS', T('プレスリリースのタイトル'))]
def news():
    tabs = [('all', 'ALL'), ('news', 'NEWS'), ('press', 'PRESS'), ('product', 'PRODUCT'), ('school', 'SCHOOL'), ('recruit', 'RECRUIT')]
    tb = ''.join(f'<button type="button" data-k="{k}" aria-pressed="{"true" if k == "all" else "false"}">{n}</button>' for k, n in tabs)
    rows = ''.join(f'<a class="nrow" href="news-detail.html" data-k="{k}"><time>{d}</time><span class="k">{c}</span><span class="t">{t}</span><span class="ar" aria-hidden="true">→</span></a>' for d, k, c, t in NEWS)
    body = f'''{hero('NEWS', ['お知らせ'], 'エアステージからのお知らせ、プレスリリース、サービスの最新情報です。', crumbs('お知らせ'), 'NEWS')}
<section class="sec" style="padding-top:24px">
<div class="wrap">
<div class="tabs" role="group" aria-label="カテゴリで絞り込み" data-tabs="#nl" data-r>{tb}</div>
<div class="nlist" id="nl">{rows}</div>
<nav class="pager" aria-label="ページ送り"><a href="news.html" aria-current="page">1</a><a href="news.html">2</a><a href="news.html">3</a><a class="next" href="news.html">NEXT →</a></nav>
</div>
</section>'''
    page('news.html', 'お知らせ', 'news', body, 'エアステージ株式会社のお知らせ一覧。')

def news_detail():
    body = f'''<article class="article">
<div class="narrow">
<div class="ah" style="display:flex;flex-direction:column;align-items:flex-start;gap:28px;margin-bottom:56px">
{crumbs(('お知らせ', 'news.html'), 'DX認定事業者の認定を取得しました')}
<p class="meta" data-i><time>2026.11.05</time><span class="k">NEWS</span></p>
<h1 class="min">{lines('経済産業省「DX認定事業者」の', '認定を取得しました')}</h1>
</div>
<figure class="thumb"><img src="img/news_thumb.jpg" alt="オフィスでハイタッチをする二人"></figure>
<div class="prose">
<p data-r>{T('リード文。2〜3行でお知らせの要点')}</p>
<h2 class="min" data-r>{T('本文の見出し')}</h2>
<p data-r>{T('本文。段落・リンク・箇条書き・画像を、CMSのエディタで自由に入れられます')}</p>
<ul data-r><li>{T('箇条書き')}</li><li>{T('箇条書き')}</li></ul>
<h2 class="min" data-r>本件に関するお問い合わせ</h2>
<p data-r>エアステージ株式会社　{T('担当部署')}</p>
</div>
<nav class="pn" aria-label="前後の記事"><a href="news-detail.html">← ISO/IEC 27001（ISMS）認証を取得しました</a><a href="news-detail.html" style="text-align:right">{T('次の記事のタイトル')} →</a></nav>
<p style="text-align:center;margin-top:64px"><a class="btn ghost" href="news.html">お知らせ一覧へ</a></p>
</div>
</article>'''
    page('news-detail.html', 'DX認定事業者の認定を取得しました', 'news', body, 'お知らせ：経済産業省「DX認定事業者」の認定を取得しました。')

# ---------------------------------------------------------------- recruit
JOBS = [('infra', 'インフラエンジニア', 'INFRASTRUCTURE'), ('ai', 'AIエンジニア', 'AI INTEGRATION'), ('soc', 'SOCアナリスト', 'SECURITY OPERATION')]
def recruit():
    works = ['働き方の制度', '資格取得支援', '研修・教育', 'AI活用の環境', '休暇制度', '福利厚生']
    wk = ''.join(f'<div><i>{i+1:02d}</i><h3 class="min">{T(w)}</h3><p>{T("制度の内容を1〜2行で")}</p></div>' for i, w in enumerate(works))
    jb = ''.join(f'''<a class="item" href="recruit-job.html?job={k}" data-img="img/{"sol_infra" if k == "infra" else "sol_ai" if k == "ai" else "sol_soc"}.jpg"><span class="no">{i+1:02d}</span><span class="nm"><span class="cap">{e}</span><span class="min">{T(n)}</span></span><span class="ds">正社員　／　東京都新宿区（高田馬場）<br>{T('職種の概要。2行程度')}</span><span class="ar" aria-hidden="true">→</span></a>''' for i, (k, n, e) in enumerate(JOBS))
    flow = [('応募', 'フォームから。カジュアル面談も選べます。'), ('書類選考', f'{T("日数")}以内にご連絡します。'), ('面接', f'{T("回数")}回。オンラインも可。'), ('内定', '条件をご説明し、入社日を相談します。')]
    fl = ''.join(f'<div class="step"><b>{i+1:02d}</b><h3 class="min">{a}</h3><p>{b}</p></div>' for i, (a, b) in enumerate(flow))
    faqs = [('未経験でも応募できますか？', T('回答')), ('リモートワークはできますか？', T('回答')), ('選考にはどのくらいの期間がかかりますか？', T('回答'))]
    fq = ''.join(f'<details><summary><b>Q{i+1}</b><span>{q}</span><i aria-hidden="true"></i></summary><p class="a">{a}</p></details>' for i, (q, a) in enumerate(faqs))
    body = f'''<section class="ph split" style="background:var(--night);color:#f2f2f0">
<div class="wrap">
<div class="txt">
{crumbs('採用情報')}
<p class="cap" style="color:#9aa3ae" data-i>RECRUIT</p>
<h1 class="min">{lines('AIと働く時代の、', 'インフラをつくる。')}</h1>
<p class="lead" style="color:#c9ccd2" data-i>設計も調査もコードもAIと進め、人は判断と責任に集中する。インフラ・クラウド・AI・SOC・開発の領域で、自分で考え、提案できるエンジニアを募集しています。</p>
<div style="display:flex;flex-wrap:wrap;gap:16px" data-i><a class="btn light" href="#jobs">募集職種を見る</a><a class="btn ghost" href="recruit-entry.html" style="color:#f2f2f0;border-color:#f2f2f0">応募する</a></div>
</div>
<div class="im"><img src="img/rec_hero.jpg" alt="明るいオフィスで打ち合わせをするメンバー"></div>
</div>
</section>
{marquee(['JOIN US', 'AIR STAGE', 'JOIN US', 'AIR STAGE'], True).replace('class="marquee dark"', 'class="marquee dark" style="background:var(--night);color:#f2f2f0"')}
<section class="sec">
<div class="wrap">
{head('OUR WORK', ['エアステージの仕事'])}
<div class="tiles">
<div class="tile"><div class="im"><img src="img/rec_work1.jpg" alt="ホワイトボードの前で話し合うチーム"></div><span class="cap">01 — FOR BUSINESS</span><h3 class="min">大企業の重要システムを支える</h3><p>{T('法人向けの仕事内容。関われる領域、チームの規模、身につくスキルなど')}</p></div>
<div class="tile"><div class="im"><img src="img/rec_work2.jpg" alt="ノートパソコンを囲んで笑顔で話す三人"></div><span class="cap">02 — FOR PERSONAL</span><h3 class="min">自社サービスとスクールをつくる</h3><p>{T('個人向け事業での仕事内容。企画から関われる、講師として教える、など')}</p></div>
</div>
</div>
</section>
<section class="sec paper">
<div class="wrap">
{head('WORK STYLE', ['働き方・制度'], '実際にある制度だけを載せます。')}
<div class="svc">{wk}</div>
</div>
</section>
<section class="sec night" id="jobs">
<div class="wrap">
{head('POSITIONS', ['募集職種'], '募集中の職種です。職種名は例です。')}
<div class="list" data-peek>{jb}</div>
</div>
</section>
<section class="sec">
<div class="wrap">
{head('SELECTION', ['選考の流れ'])}
<div class="steps" style="--n:4">{fl}</div>
</div>
</section>
<section class="sec paper">
<div class="wrap narrow">
{head('FAQ', ['よくある質問'])}
<div class="faq">{fq}</div>
</div>
</section>
{cta(['まずは話を', '聞いてみたい方も。'], 'カジュアルな面談も受け付けています。応募フォームの「応募の種類」から選べます。', 'Entry', 'recruit-entry.html')}'''
    page('recruit.html', '採用情報', 'recruit', body, 'エアステージ株式会社の採用情報。')

def recruit_job():
    spec = [('仕事内容', T('担当する業務の内容')), ('必須条件', T('必須のスキル・経験')), ('歓迎条件', T('あれば歓迎するスキル・経験')), ('雇用形態', f'正社員（試用期間{T("期間")}）'), ('勤務地', '東京都新宿区高田馬場2丁目14-5 第1いさみやビル5F'),
            ('勤務時間', T('時間')), ('給与', T('金額・条件')), ('休日休暇', T('内容')), ('福利厚生', T('内容')), ('選考フロー', f'応募 → 書類選考 → 面接（{T("回数")}回） → 内定')]
    sp = ''.join(f'<tr><th scope="row">{a}</th><td>{b}</td></tr>' for a, b in spec)
    body = f'''{hero('POSITION — INFRASTRUCTURE', [T('インフラエンジニア')], T('職種の概要。どんなチームで、何を任されるか'), crumbs(('採用情報', 'recruit.html'), '募集要項'), '', '<div class="badges" data-i><span class="badge on">募集中</span><span class="badge">正社員</span><span class="badge">インフラ</span></div>')}
<section class="sec" style="padding-top:24px">
<div class="wrap job">
<table class="spec"><tbody>{sp}</tbody></table>
<aside class="apply" data-r><p class="cap" style="color:#9aa3ae">ENTRY</p><h2 class="min" style="font-size:22px">この職種に応募する</h2><p>応募フォームの職種欄に、この職種が選ばれた状態で開きます。</p><a class="btn light" href="recruit-entry.html?job=infra">応募する <span aria-hidden="true">→</span></a><a class="more" href="recruit-entry.html?job=infra&amp;kind=casual" style="color:#f2f2f0">カジュアル面談を希望する</a></aside>
</div>
</section>
<div class="mbar"><a class="btn" href="recruit-entry.html?job=infra">この職種に応募する</a></div>'''
    page('recruit-job.html', '募集要項', 'recruit', body, '募集要項：インフラエンジニア。')

def field(name, label, typ='text', req=True, help_='', ac='', opts=None, err='入力してください'):
    badge = '<span class="req">必須</span>' if req else '<span class="opt">任意</span>'
    r = ' required' if req else ''
    a = f' autocomplete="{ac}"' if ac else ''
    h = f'<p class="help" id="{name}-h">{help_}</p>' if help_ else ''
    d = f' aria-describedby="{name}-h"' if help_ else ''
    if typ == 'textarea': inp = f'<textarea id="{name}" name="{name}"{r}{d}></textarea>'
    elif typ == 'select': inp = f'<select id="{name}" name="{name}"{r}><option value="">選択してください</option>' + ''.join(f'<option value="{v}">{t}</option>' for v, t in opts) + '</select>'
    elif typ == 'file': inp = f'<div class="file"><input id="{name}" name="{name}" type="file" accept=".pdf" multiple{d}></div>'
    else: inp = f'<input id="{name}" name="{name}" type="{typ}"{a}{r}{d}>'
    return f'<div class="fld"><label for="{name}">{label} {badge}</label>{inp}{h}<p class="err" role="alert">{err}</p></div>'

def choice(name, legend, opts, typ='radio', req=True):
    badge = '<span class="req">必須</span>' if req else '<span class="opt">任意・複数可</span>'
    o = ''.join(f'<label><input type="{typ}" name="{name}" value="{v}">{t}</label>' for v, t in opts)
    return f'<fieldset class="fld"{" data-req" if req else ""}><legend>{legend} {badge}</legend><div class="opts">{o}</div><p class="err" role="alert">選択してください</p></fieldset>'

FLOW = '<ol class="flow" aria-label="入力の流れ"><li aria-current="step"><b>01</b>INPUT 入力</li><li><b>02</b>CONFIRM 確認</li><li><b>03</b>COMPLETE 完了</li></ol>'
CONFIRM = '<div class="confirm"><p>入力内容をご確認ください。よろしければ「送信する」を押してください。</p><dl></dl><div class="acts"><button type="button" class="btn ghost" data-back>← 修正する</button><button type="button" class="btn" data-send>送信する <span aria-hidden="true">→</span></button></div><p class="help" style="font-size:12px;color:#666">これはデザインの確認用です。送信しても実際には届きません。</p></div>'

def recruit_entry():
    form = ''.join([
        choice('kind', '応募の種類', [('apply', '選考に応募する'), ('casual', 'カジュアル面談を希望する')]),
        field('job', '応募職種', 'select', opts=[(k, f'[{n}]') for k, n, e in JOBS] + [('other', 'その他')], err='選択してください'),
        field('name', 'お名前', ac='name'), field('kana', 'ふりがな'),
        field('email', 'メールアドレス', 'email', ac='email', err='メールアドレスを正しく入力してください'), field('tel', '電話番号', 'tel', ac='tel'),
        field('exp', 'ITの実務経験', 'select', opts=[('0', '未経験'), ('1', '1年未満'), ('2', '1〜3年'), ('3', '3〜5年'), ('5', '5年以上')], err='選択してください'),
        field('files', '履歴書・職務経歴書', 'file', False, 'PDF、合計10MBまで。カジュアル面談の場合は不要です。'),
        field('url', 'ポートフォリオ・GitHubなどのURL', 'url', False, err='URLを正しく入力してください'),
        field('msg', '志望動機・自己PR', 'textarea', False, 'カジュアル面談の場合は、聞いてみたいことを書いてください。'),
    ])
    body = f'''{hero('ENTRY', ['応募フォーム'], '選考への応募と、カジュアル面談のお申し込みを受け付けています。', crumbs(('採用情報', 'recruit.html'), '応募フォーム'), 'ENTRY')}
<section class="sec" style="padding-top:24px">
<div class="wrap narrow" data-formbox>
{FLOW}
<form class="form" data-flow="recruit-thanks.html" novalidate>
{form}
<label class="agree"><input type="checkbox" name="agree"><span>応募者の<a href="privacy.html">個人情報の取扱い</a>に同意する</span></label>
<button type="submit" class="btn" style="align-self:stretch">入力内容を確認する <span aria-hidden="true">→</span></button>
</form>
{CONFIRM}
</div>
</section>'''
    page('recruit-entry.html', '応募フォーム', 'recruit', body, 'エアステージ株式会社の応募フォーム。')

# ---------------------------------------------------------------- contact
def contact():
    routes = [('FOR BUSINESS', '法人のご相談', 'インフラ・開発・AI・SOC、お見積り・資料のご依頼はこのページのフォームから。', '#form', 'FORM ↓'),
              ('AI SCHOOL / PRODUCTS', 'AIスクール・個人向けサービス', '受講や各サービスのご利用については、それぞれの窓口でお受けしています。', 'school/index.html', 'AI SCHOOL →'),
              ('RECRUIT', '採用について', '応募・カジュアル面談のご希望は、採用の応募フォームからお願いします。', 'recruit-entry.html', 'ENTRY →')]
    rt = ''.join(f'<a class="route" href="{h}" data-r><p class="cap">{e}</p><h3 class="min">{t}</h3><p>{d}</p><span class="go">{g}</span></a>' for e, t, d, h, g in routes)
    form = ''.join([
        choice('kind', 'お問い合わせの種類', [('service', 'サービスのご相談'), ('estimate', 'お見積り・資料のご依頼'), ('partner', '協業・パートナーのご相談'), ('other', '取材・その他')]),
        field('company', '会社名', ac='organization'), field('dept', '部署・役職', req=False),
        field('name', 'お名前', ac='name'), field('kana', 'ふりがな'),
        field('email', 'メールアドレス', 'email', ac='email', err='メールアドレスを正しく入力してください'), field('tel', '電話番号', 'tel', False, ac='tel'),
        choice('area', 'ご関心の領域', [(s['id'], s['name']) for s in SOL] + [('undecided', 'まだ決まっていない')], 'checkbox', False),
        field('msg', 'お問い合わせ内容', 'textarea', True, '現在の状況やご希望の時期など、わかる範囲で構いません。'),
    ])
    body = f'''{hero('CONTACT', ['お問い合わせ'], '要件が固まっていない段階でも、お気軽にご相談ください。担当者よりご連絡します。', crumbs('お問い合わせ'), 'CONTACT')}
<section class="sec" style="padding-top:24px;padding-bottom:96px">
<div class="wrap"><div class="routes" data-g>{rt}</div></div>
</section>
<section class="sec paper" id="form">
<div class="wrap fbox">
<div data-formbox>
{head('FORM — BUSINESS', ['法人のお問い合わせ'])}
{FLOW}
<form class="form" data-flow="contact-thanks.html" novalidate>
{form}
<label class="agree"><input type="checkbox" name="agree"><span><a href="privacy.html">個人情報の取扱い</a>に同意する</span></label>
<button type="submit" class="btn" style="align-self:stretch">入力内容を確認する <span aria-hidden="true">→</span></button>
</form>
{CONFIRM}
</div>
<aside class="side">
<div class="card" data-r><p class="cap">TEL</p><p class="en" style="font-size:24px;font-weight:200">{T('電話番号')}</p><p style="font-size:13px;color:#555">受付時間　{T('平日 00:00〜00:00')}</p></div>
<div class="card" data-r><p class="cap">ADDRESS</p><p style="font-size:14px">〒169-0075 東京都新宿区高田馬場2丁目14-5 第1いさみやビル5F</p><a class="more" href="company.html#c-access">Access <span aria-hidden="true">→</span></a></div>
</aside>
</div>
</section>'''
    page('contact.html', 'お問い合わせ', 'contact', body, 'エアステージ株式会社へのお問い合わせ。')

def thanks(fname, title, h, p, sec, back):
    body = f'''<section class="done">
<div class="wrap">
<svg class="mark" viewBox="0 0 88 88" aria-hidden="true"><circle cx="44" cy="44" r="42"/><path d="M27 45 l12 12 l23 -26"/></svg>
{crumbs(title)}
<p class="cap" data-i>COMPLETE</p>
<h1 class="min">{lines(*h)}</h1>
<p data-i>{p}</p>
<p data-i style="font-size:13px;color:#666">確認メールが届かない場合は、迷惑メールフォルダをご確認ください。</p>
<div data-i style="display:flex;flex-wrap:wrap;gap:16px"><a class="btn" href="index.html">トップへ戻る</a><a class="btn ghost" href="{back[1]}">{back[0]}</a></div>
</div>
</section>'''
    page(fname, title, sec, body, title)

def policy(fname, title, en, toc):
    tc = ''.join(f'<li><a href="#p{i+1}">{i+1}. {t}</a></li>' for i, t in enumerate(toc))
    secs = ''.join(f'<h2 class="min" id="p{i+1}" data-r>{i+1}. {t}</h2><p data-r>{T("本文。今のサイトの文章を移します")}</p>' for i, t in enumerate(toc))
    body = f'''<article class="article">
<div class="narrow">
<div style="display:flex;flex-direction:column;align-items:flex-start;gap:28px;margin-bottom:56px">
{crumbs(title)}
<p class="cap" data-i>{en}</p>
<h1 class="min">{lines(title)}</h1>
<p class="meta" data-i style="font-size:13px">制定日 {T('年月日')}　／　最終改定日 {T('年月日')}</p>
</div>
<div class="prose">
<nav class="toc" aria-label="目次" data-r><p class="cap">CONTENTS</p><ol>{tc}</ol></nav>
{secs}
<p data-r style="text-align:right">エアステージ株式会社<br>代表取締役　{T('氏名')}</p>
</div>
</div>
</article>'''
    page(fname, title, 'about', body, title)

def notfound():
    body = f'''<section class="done">
<div class="wrap">
<p class="huge" aria-hidden="true">{lines('404')}</p>
<p class="cap" data-i>PAGE NOT FOUND</p>
<h1 class="min">{lines('ページが見つかりませんでした')}</h1>
<p data-i>お探しのページは、移動または削除された可能性があります。</p>
<div data-i style="display:flex;flex-wrap:wrap;gap:16px"><a class="btn" href="index.html">トップへ</a><a class="btn ghost" href="solutions.html">法人向けソリューション</a><a class="btn ghost" href="contact.html">お問い合わせ</a></div>
</div>
</section>'''
    page('404.html', 'ページが見つかりません', '', body, 'ページが見つかりません')

if __name__ == '__main__':
    solutions_index(); [solution_detail(s) for s in SOL]
    about(); company(); products(); product_detail(); news(); news_detail()
    recruit(); recruit_job(); recruit_entry(); contact()
    thanks('contact-thanks.html', '送信完了', ['お問い合わせを', '受け付けました。'], f'ご入力いただいたメールアドレスに、確認のメールをお送りしました。内容を確認のうえ、{T("n営業日以内")}に担当者よりご連絡します。', 'contact', ('お知らせを見る', 'news.html'))
    thanks('recruit-thanks.html', '応募完了', ['ご応募ありがとう', 'ございました。'], f'ご入力いただいたメールアドレスに、確認のメールをお送りしました。{T("n営業日以内")}に、採用担当よりご連絡します。', 'recruit', ('採用情報へ戻る', 'recruit.html'))
    policy('privacy.html', '個人情報の取扱い', 'PRIVACY POLICY', ['基本方針', '個人情報の取得', '利用目的', '第三者への提供', '安全管理', '開示等のご請求', 'お問い合わせ窓口'])
    policy('security-policy.html', '情報セキュリティ方針', 'SECURITY POLICY', ['目的', '適用範囲', '情報セキュリティの取り組み', '教育', '継続的な改善'])
    policy('dx.html', 'DX推進の取り組み', 'DX', ['経営ビジョン', 'DX戦略', '推進体制', '人材の育成', '成果指標'])
    notfound()
    print('ok')
