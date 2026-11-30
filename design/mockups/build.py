# -*- coding: utf-8 -*-
"""デザインカンプ（HTML）を生成する。文章はAIの下書き（サンプル）。"""
import pathlib
OUT = pathlib.Path(__file__).parent

HEAD = """<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><link rel="stylesheet" href="style.css"></head><body>"""
HEADER = """<header class="hd"><div class="wrap">
<a class="logo" href="top.html"><i></i>ひかり社会保険労務士事務所</a>
<nav class="nav"><a href="#">事務所案内</a><a href="service.html">サービス紹介</a><a href="#">お客様の声</a><a href="#">よくあるご質問</a><a href="#">お知らせ</a><a href="#">コラム</a></nav>
<div class="tel">平日9:00〜18:00<b>045-123-4567</b></div>
<a class="btn pri" href="contact.html">お問い合わせ</a>
<span class="menu-btn">メニュー</span></div></header>"""
CTA = """<section class="cta-band"><div class="wrap"><h2>まずは、お気軽にご相談ください</h2>
<p>就業規則・助成金・労務のお悩みを、所長が直接お伺いします。<br>オンラインでのご相談は、全国から承ります。</p>
<a class="btn pri" href="contact.html">お問い合わせはこちら</a>
<div class="tel2">お電話でのご相談（平日9:00〜18:00）<b>045-123-4567</b></div></div></section>"""
FOOTER = """<footer class="ft"><div class="wrap"><div>
<b style="color:#fff;font-size:16px">ひかり社会保険労務士事務所</b><br>
〒231-0015 神奈川県横浜市中区尾上町1丁目2番3号 ひかりビル5階<br>
TEL 045-123-4567 ／ FAX 045-123-4568<br>平日 9:00〜18:00（土日祝休み）</div>
<div><a href="#">事務所案内</a><a href="service.html">サービス紹介</a><a href="#">お客様の声</a><br><a href="#">よくあるご質問</a><a href="#">お知らせ</a><a href="#">コラム</a><br><a href="contact.html">お問い合わせ</a><a href="#">プライバシーポリシー</a></div>
<div class="copy">© 2026 ひかり社会保険労務士事務所　※デザインカンプ（文章・数字・写真枠はサンプル）</div></div></footer>
<div class="spbar"><a class="t" href="#">電話する</a><a class="c" href="contact.html">お問い合わせ</a></div></body></html>"""

def page(title, body):
    return HEAD.format(title=title) + HEADER + body + FOOTER

top = """
<section class="hero"><div class="wrap"><div>
<h1>助成金も、就業規則も、労務の不安も。<br>担当が変わらず、<br class="pc">最後まで私が対応します。</h1>
<p>従業員10〜50名の会社様の労務を、所長が直接サポートします。<br>顧問契約はもちろん、スポットでのご相談もお受けしています。</p>
<div class="cta"><a class="btn pri" href="contact.html">お問い合わせ・ご相談</a><a class="btn ghost" href="service.html">サービスを見る</a></div>
</div><div class="ph photo">所長のプロフィール写真</div></div></section>
<div class="wrap"><div class="nums">
<div class="num"><b>42<small>件</small></b><span>助成金の支給決定</span><em>申請45件のうち（直近3年：2023年11月〜2026年10月）</em></div>
<div class="num"><b>38<small>社</small></b><span>顧問先</span><em>製造・運送・介護の会社様が中心</em></div>
<div class="num"><b>1<small>人</small></b><span>担当者は変わりません</span><em>所長が最後まで対応</em></div>
<div class="num"><b>全国</b><span>オンライン対応</span><em>ご来所・オンラインを選べます</em></div></div></div>
<section class="sec"><div class="wrap"><div class="sec-title"><h2>サービス</h2><small>3つのサービスで、会社の労務を支えます</small></div>
<div class="grid3">
<div class="card"><div class="icon">顧</div><h3>顧問契約</h3><p>日々の労務のご相談から、法改正への対応まで。担当が変わらないから、安心してご相談いただけます。</p><a class="more" href="service.html">詳しく見る ›</a></div>
<div class="card"><div class="icon">助</div><h3>助成金</h3><p>使える助成金の確認から、申請、受給まで。直近3年で、申請45件のうち42件が支給決定しています。</p><a class="more" href="service.html">詳しく見る ›</a></div>
<div class="card"><div class="icon">規</div><h3>就業規則の作成</h3><p>従業員が増えて、ルールが追いつかなくなったときに。会社の実情に合わせて作成します。</p><a class="more" href="service.html">詳しく見る ›</a></div>
</div></div></section>
<section class="sec sky"><div class="wrap"><div class="sec-title"><h2>選ばれる理由</h2></div>
<div class="grid4">
<div class="card reason"><div class="icon">1</div><h3>助成金の実績</h3><p>直近3年で、申請45件のうち42件が支給決定。</p></div>
<div class="card reason"><div class="icon">2</div><h3>担当が変わらない</h3><p>ご相談は、所長が直接対応します。</p></div>
<div class="card reason"><div class="icon">3</div><h3>スポット相談もOK</h3><p>顧問契約でなくても、ご相談いただけます。</p></div>
<div class="card reason"><div class="icon">4</div><h3>全国オンライン対応</h3><p>ご来所もオンラインも、選べます。</p></div>
</div></div></section>
<section class="sec"><div class="wrap"><div class="sec-title"><h2>こんなときに、ご相談ください</h2></div>
<div class="grid3">
<div class="card"><h3>従業員が増えて、ルールが追いつかない</h3><p>10名を超えた、20〜30名になった。就業規則の見直しをご検討ください。</p></div>
<div class="card"><h3>使える助成金を知りたい</h3><p>自社が対象になる助成金があるか、まずは確認いたします。</p></div>
<div class="card"><h3>労働時間・残業代が不安</h3><p>今のやり方で問題ないか、現状をお伺いしてお答えします。</p></div>
</div></div></section>
<section class="sec sky"><div class="wrap"><div class="sec-title"><h2>お客様の声</h2></div>
<div class="grid2">
<div class="card voice"><p>「担当が変わらないので、毎回ゼロから説明しなくて済みます。」</p><small>製造業・従業員30名（サンプル）</small></div>
<div class="card voice"><p>「助成金の申請を任せて、本業に集中できました。」</p><small>運送業・従業員20名（サンプル）</small></div>
</div></div></section>
<section class="sec"><div class="wrap"><div class="two">
<div><div class="sec-title" style="text-align:left;margin-bottom:24px"><h2>お知らせ</h2></div>
<div class="list">
<div class="row" style="grid-template-columns:100px 1fr"><time>2026.11.20</time><span><span class="chip">法改正</span>　○○の改正について（サンプル）</span></div>
<div class="row" style="grid-template-columns:100px 1fr"><time>2026.11.10</time><span><span class="chip">事務所</span>　年末年始の営業について（サンプル）</span></div>
<div class="row" style="grid-template-columns:100px 1fr"><time>2026.10.28</time><span><span class="chip">法改正</span>　○○の変更点のまとめ（サンプル）</span></div></div></div>
<div><div class="sec-title" style="text-align:left;margin-bottom:24px"><h2>コラム</h2></div>
<div class="list">
<div class="row" style="grid-template-columns:100px 1fr"><time>2026.11.15</time><span><span class="chip">助成金</span>　助成金の申請前に確認すること（サンプル）</span></div>
<div class="row" style="grid-template-columns:100px 1fr"><time>2026.10.30</time><span><span class="chip">就業規則</span>　従業員が10名を超えたら（サンプル）</span></div>
<div class="row" style="grid-template-columns:100px 1fr"><time>2026.10.12</time><span><span class="chip">残業代</span>　労働時間の管理の基本（サンプル）</span></div></div></div>
</div></div></section>
<section class="sec sky"><div class="wrap"><div class="msg"><div class="ph photo">所長のプロフィール写真</div>
<div><h2 style="margin-bottom:16px">所長 丸山 浩之</h2><p>社会保険労務士として14年。最初の5年は別の事務所で経験を積み、開業して9年目を迎えました。得意分野は、助成金と就業規則です。</p>
<p style="font-weight:700;color:var(--navy)">「担当が変わらず、最後まで私が対応します」</p><a class="btn ghost" href="#">事務所案内を見る</a></div></div></div></section>
<section class="sec"><div class="wrap"><div class="sec-title"><h2>アクセス</h2></div>
<div class="two"><div class="ph map">地図（Googleマップ）</div>
<div><h3>ひかり社会保険労務士事務所</h3><p>〒231-0015 神奈川県横浜市中区尾上町1丁目2番3号 ひかりビル5階</p>
<p>JR根岸線 関内駅から徒歩6分<br>駐車場はございません。近隣のコインパーキングをご案内します。</p>
<p>平日 9:00〜18:00（土日祝休み）<br>事前にご連絡いただければ、夜間・土曜日のご相談も承ります。</p></div></div></div></section>
""" + CTA

service = """
<section class="ptitle"><div class="wrap"><div class="crumb">TOP ＞ サービス紹介</div><h1>サービス紹介</h1>
<div class="anchors"><a href="#komon">顧問契約</a><a href="#joseikin">助成金</a><a href="#shugyo">就業規則の作成</a></div></div></section>
<div class="wrap">
<section class="svc" id="komon"><h2>顧問契約</h2><p style="margin-top:16px">日々の労務のご相談から、法改正への対応まで、所長が直接お答えします。担当が変わらないので、会社の事情を、毎回ご説明いただく必要がありません。</p>
<ul class="check"><li>就業規則・労働時間・残業代のご相談</li><li>法改正のお知らせと、対応のご案内</li><li>従業員の入退社に伴う手続き</li></ul>
<div class="price"><b>月3万円〜（税別）</b><small>従業員数などにより変わります</small></div></section>
<section class="svc" id="joseikin"><h2>助成金</h2><p style="margin-top:16px">使える助成金の確認から、申請、受給まで。会社の状況に合う助成金を、一緒に探します。</p>
<div class="grid3" style="margin:24px 0">
<div class="case"><b>実績</b><br>直近3年（2023年11月〜2026年10月）で、申請45件のうち、42件が支給決定</div>
<div class="case"><b>事例①</b>（業種・規模）<br>内容のサンプル。会社名は出しません。</div>
<div class="case"><b>事例②</b>（業種・規模）<br>内容のサンプル。会社名は出しません。</div></div>
<div class="price"><b>着手金3万円＋成功報酬20%（税別）</b><small>成功報酬は、実際に受け取った助成金の額に対する割合です</small></div>
<p>助成金の申請をきっかけに、顧問契約で、日々のご相談も承っています。</p>
<div class="note">助成金の受給は審査によるもので、お約束できるものではありません。</div></section>
<section class="svc" id="shugyo"><h2>就業規則の作成</h2><p style="margin-top:16px">従業員が増えて、ルールが追いつかなくなったときに。会社の実情に合わせて、就業規則を作成・見直しします。</p>
<ul class="check"><li>現状のヒアリング</li><li>会社に合わせた規則の作成</li><li>従業員への周知のご案内</li></ul>
<div class="price"><b>15万円〜（税別）</b><small>内容により変わります</small></div></section></div>
""" + CTA

contact = """
<section class="ptitle"><div class="wrap"><div class="crumb">TOP ＞ お問い合わせ</div><h1>お問い合わせ</h1></div></section>
<section class="sec" style="padding:56px 0"><div class="wrap" style="max-width:860px">
<ol class="steps"><li class="on">1 入力</li><li>2 確認</li><li>3 完了</li></ol>
<div class="warn">本フォームは、事業主様・企業の人事労務ご担当者様のご相談窓口です。従業員の方個人からの、お勤め先に関するご相談には対応しておりません。</div>
<div class="fm">
<div class="f"><div class="lb">お名前<span class="req">必須</span></div><div class="in">例）山田 太郎</div></div>
<div class="f"><div class="lb">会社名<span class="req">必須</span></div><div class="in">例）株式会社○○</div></div>
<div class="f"><div class="lb">メールアドレス<span class="req">必須</span></div><div class="in">例）example@example.com</div></div>
<div class="f"><div class="lb">ご相談の種類<span class="req">必須</span></div><div class="opts"><span>顧問契約</span><span>助成金</span><span>就業規則</span><span>その他</span></div></div>
<div class="f"><div class="lb">ご相談内容<span class="req">必須</span></div><div class="in ta">ご相談の内容を、できる範囲でご記入ください。</div></div>
<div class="f"><div class="lb">電話番号<span class="opt">任意</span></div><div class="in">例）045-000-0000</div></div>
<div class="f"><div class="lb">従業員数<span class="opt">任意</span></div><div class="in">選択してください（〜10名／11〜30名／31〜50名／51名以上）</div></div>
<div class="f"><div class="lb">ご希望の連絡方法<span class="opt">任意</span></div><div class="opts"><span>電話</span><span>メール</span></div></div>
<div class="f"><div class="lb">来所かオンラインか<span class="opt">任意</span></div><div class="opts"><span>来所</span><span>オンライン</span></div></div>
<div class="agree">☐ <a href="#">プライバシーポリシー</a>に同意します<span class="req">必須</span></div>
<div class="submit"><a class="btn pri" href="#">確認画面へ進む</a></div></div>
<div class="tel-box">お電話でのお問い合わせ（平日9:00〜18:00）<b>045-123-4567</b></div></div></section>
"""
for name, title, body in [("top","TOP",top),("service","サービス紹介",service),("contact","お問い合わせ",contact)]:
    (OUT / f"{name}.html").write_text(page("ひかり社会保険労務士事務所｜"+title, body), encoding="utf-8")
print("built")
