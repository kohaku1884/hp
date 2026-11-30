# -*- coding: utf-8 -*-
"""サイトマップ・ワイヤーフレームのHTML（PDF用）を生成する"""
import pathlib
OUT = pathlib.Path(__file__).parent

CSS = """
@page{size:A4}
*{box-sizing:border-box}
body{font-family:"IPAGothic","游ゴシック","Yu Gothic","メイリオ",sans-serif;font-size:9.5pt;line-height:1.7;color:#1f2937;margin:0}
h1{font-size:19pt;color:#1e3a5f;border-bottom:3px solid #1e3a5f;padding-bottom:6px;margin:0 0 6px}
h2{font-size:13pt;color:#fff;background:#1e3a5f;padding:3px 10px;margin:20px 0 10px;break-after:avoid}
h3{font-size:11pt;color:#1e3a5f;border-left:4px solid #5b8cc4;padding-left:8px;margin:14px 0 6px;break-after:avoid}
p{margin:4px 0}
table{border-collapse:collapse;width:100%;margin:6px 0 10px;font-size:8.5pt}
th{background:#e8eef6;color:#1e3a5f;text-align:left}
th,td{border:1px solid #b8c4d4;padding:3px 6px;vertical-align:top}
tr{break-inside:avoid}
code{font-family:"IPAGothic",monospace;background:#f3f4f6;padding:0 3px;border-radius:3px}
.meta{color:#5b6675;font-size:9pt;margin-bottom:8px}
.tree ul{list-style:none;padding-left:26px;border-left:2px solid #b8c4d4;margin:2px 0 2px 12px}
.tree>ul{border:0;margin:0;padding:0}
.tree li{position:relative;margin:5px 0}
.tree ul li::before{content:"";position:absolute;left:-26px;top:13px;width:22px;border-top:2px solid #b8c4d4}
.node{display:inline-block;background:#eaf1f9;border:1px solid #1e3a5f;border-radius:6px;padding:2px 10px;font-size:9.5pt}
.node small{color:#5b6675;margin-left:6px;font-size:8pt}
.node.top{background:#1e3a5f;color:#fff}.node.top small{color:#cdd8e6}
.two{display:flex;gap:14px;align-items:flex-start}
.wf{border:2px solid #6b7280;background:#fff;padding:6px;font-size:7.5pt;line-height:1.4}
.wf.pc{width:122mm}.wf.sp{width:46mm}
.b{background:#e5e7eb;border:1px dashed #9ca3af;margin:4px 0;padding:6px 4px;text-align:center;color:#374151}
.b.h{background:#d1d5db}.b.ph{background:#cbd5e1;min-height:30mm;display:flex;align-items:center;justify-content:center}
.b.cta{background:#9ca3af;color:#fff}
.row{display:flex;gap:4px}.row>*{flex:1}
.cap{font-size:8pt;color:#5b6675;margin-top:2px}
.note{background:#f6f9fd;border-left:4px solid #5b8cc4;padding:6px 10px;margin:8px 0}
pre{font-family:"IPAGothic",monospace;font-size:8pt;background:#f6f7f9;border:1px solid #d5dce6;border-radius:4px;padding:6px 8px;white-space:pre-wrap;margin:4px 0 8px}
.pb{break-before:page}
"""

def b(t, cls=""): return f'<div class="b {cls}">{t}</div>'
def row(*items): return '<div class="row">' + "".join(items) + "</div>"

top_pc = "".join([
 b("ヘッダー：ロゴ ／ ナビ ／ 電話番号 ／ お問い合わせボタン","h"),
 row(b("キャッチコピー・サブコピー・ボタン2つ"), b("所長の写真","ph")),
 row(b("実績：支給決定42件"),b("顧問先38社"),b("担当者が変わらない"),b("全国オンライン")),
 b("サービス（顧問契約／助成金／就業規則）3つのカード"),
 b("選ばれる理由 4つ"),
 b("こんなときにご相談ください 3つ"),
 b("お客様の声（抜粋1〜2件）"),
 row(b("お知らせ 最新3件<br>（自動表示）"), b("コラム 新着3件<br>（自動表示）")),
 row(b("所長の写真","ph"), b("所長のご紹介・ひとこと")),
 row(b("地図","ph"), b("営業時間・アクセス")),
 b("お問い合わせへの導線：お問い合わせ ／ 電話","cta"), b("フッター","h")])
top_sp = "".join([
 b("ロゴ ／ メニュー","h"), b("キャッチコピー<br>ボタン（2つ縦並び）"), b("所長の写真","ph"),
 row(b("実績"),b("顧問先")), row(b("担当者"),b("全国")),
 b("サービス 3つ（縦）"), b("選ばれる理由（縦）"), b("お悩み（縦）"), b("お客様の声"),
 b("お知らせ 3件"), b("コラム 3件"), b("所長のご紹介"), b("地図・営業時間"),
 b("お問い合わせへの導線","cta"), b("フッター","h"), b("［電話］［お問い合わせ］固定ボタン","cta")])
svc_pc = "".join([
 b("ヘッダー","h"), b("ページタイトル：サービス紹介 ／ ページ内リンク3つ"),
 b("顧問契約：内容 ／ 料金の目安（月3万円〜・税別）"),
 b("助成金：内容"), row(b("実績"),b("事例①"),b("事例②")),
 b("料金の目安（着手金3万円＋成功報酬20%・税別）／ 顧問契約のご案内"),
 b("注意書き：受給は審査によるもの"),
 b("就業規則の作成：内容 ／ 流れ ／ 料金の目安（15万円〜・税別）"),
 b("お問い合わせへの導線：お問い合わせ ／ 電話","cta"), b("フッター","h")])
contact_pc = "".join([
 b("ヘッダー","h"), b("ページタイトル：お問い合わせ"), b("手順：1 入力 → 2 確認 → 3 完了"),
 b("注意書き：事業主様・企業の人事労務ご担当者様の窓口（従業員個人のご相談は対象外）"),
 b("必須：お名前 ／ 会社名 ／ メールアドレス ／ ご相談の種類 ／ ご相談内容"),
 b("任意：電話番号 ／ 従業員数 ／ 連絡方法 ／ 来所かオンラインか"),
 b("個人情報の取り扱いへの同意（必須） ／ 確認画面へ進むボタン","cta"),
 b("電話でのお問い合わせ：045-123-4567"), b("フッター","h")])

html = f"""<!doctype html><html lang="ja"><head><meta charset="utf-8"><title>Sitemap and Wireframes - Hikari SR Office</title><style>{CSS}</style></head><body>
<h1>サイトマップ・ワイヤーフレーム（v1.0）</h1>
<div class="meta">ひかり社会保険労務士事務所 ホームページ制作／2026年11月30日</div>
<p>サイトの全ページと、各ページに「何を・どの順番で」置くかを、装飾なしの図で表した資料です。デザインの前に、情報の優先順位と配置を固めるためのものです。</p>

<h2>1. サイトマップ</h2>
<div class="tree"><ul><li><span class="node top">TOP <small>/</small></span><ul>
<li><span class="node">事務所案内 <small>/about/</small></span></li>
<li><span class="node">サービス紹介 <small>/service/</small></span></li>
<li><span class="node">お客様の声 <small>/voice/</small></span></li>
<li><span class="node">よくあるご質問 <small>/faq/</small></span></li>
<li><span class="node">お知らせ一覧 <small>/news/</small></span><ul><li><span class="node">お知らせ詳細 <small>/news/（記事名）/</small></span></li></ul></li>
<li><span class="node">コラム一覧 <small>/column/</small></span><ul><li><span class="node">コラム詳細 <small>/column/（記事名）/</small></span></li></ul></li>
<li><span class="node">お問い合わせ <small>/contact/</small></span><ul><li><span class="node">確認 <small>/contact/confirm/</small></span><ul><li><span class="node">完了 <small>/contact/thanks/</small></span></li></ul></li></ul></li>
<li><span class="node">プライバシーポリシー <small>/privacy/</small></span></li>
</ul></li></ul></div>
<div class="note">URLは、英小文字・短い単語で統一し、公開後に変えません。確認・完了のページは、検索には表示されません。</div>

<h2>2. ナビゲーション</h2>
<table><tr><th>場所</th><th>項目</th></tr>
<tr><td>ヘッダー（PC）</td><td>事務所案内／サービス紹介／お客様の声／よくあるご質問／お知らせ／コラム／［お問い合わせ］ボタン／電話番号</td></tr>
<tr><td>ヘッダー（スマートフォン）</td><td>ロゴ／メニューボタン／電話ボタン</td></tr>
<tr><td>フッター</td><td>上記のメニュー／プライバシーポリシー／事務所名・住所・営業時間</td></tr>
<tr><td>各ページの下部</td><td>お問い合わせへの導線（ボタン・電話番号）</td></tr>
<tr><td>画面の下部（スマートフォン）</td><td>［電話する］［お問い合わせ］の固定ボタン</td></tr></table>
<h3>顧問契約につなげる導線</h3>
<p>① TOP → サービス紹介（助成金）→ お問い合わせ　② 助成金のご案内の中で、顧問契約のメリットを伝える　③ コラム → サービス紹介 → お問い合わせ　④ すべてのページの下部に、お問い合わせへの導線</p>

<h2 class="pb">3. ワイヤーフレーム：TOP</h2>
<div class="two"><div><div class="wf pc">{top_pc}</div><div class="cap">PC</div></div>
<div><div class="wf sp">{top_sp}</div><div class="cap">スマートフォン</div></div></div>
<div class="note">TOPに「お知らせ最新3件」「コラム新着3件」を置くため、これらは、管理画面から更新できる形にします。実績の数字も、管理画面から変更できます。</div>

<h2 class="pb">4. ワイヤーフレーム：サービス紹介・お問い合わせ</h2>
<div class="two"><div><h3>サービス紹介（PC）</h3><div class="wf pc" style="width:86mm">{svc_pc}</div></div>
<div><h3>お問い合わせ（PC）</h3><div class="wf pc" style="width:86mm">{contact_pc}</div></div></div>

<h2 class="pb">5. ワイヤーフレーム：そのほかのページ（文字での表現）</h2>
<h3>事務所案内（/about/）</h3><pre>[ページタイトル：事務所案内]
[事務所の方針：ひとこと ＋ 特徴3点]
[所長のご紹介：写真 ＋ 経歴 ＋ 得意分野 ＋ ひとこと]
[スタッフのご紹介：有資格スタッフ（姓・資格・ひとこと）※顔写真なし]
[事務所概要：名称／所在地／電話・FAX／営業時間／登録番号・所属会／対応エリア]
[アクセス：地図 ＋ 最寄り駅から徒歩6分 ＋ 駐車場なし（近隣のコインパーキングをご案内）]
[お問い合わせへの導線]</pre>
<h3>お客様の声（/voice/）</h3><pre>[ページタイトル：お客様の声]
[声のカード × 2〜3：業種・規模／見出し／本文]
[お問い合わせへの導線]</pre>
<h3>よくあるご質問（/faq/）</h3><pre>[ページタイトル：よくあるご質問]
[質問と回答（開閉式）：相談の流れ／費用／スポットでの相談／オンライン対応／対象のお客様]
[お問い合わせへの導線]</pre>
<h3>お知らせ（/news/）</h3><pre>[一覧] ページタイトル ／ 分類の切り替え（すべて・法改正のお知らせ・事務所からのお知らせ・募集）／ 記事リスト（日付・分類・タイトル）／ ページ送り
[詳細] 分類・日付・タイトル ／ 本文 ／ 前後の記事 ／ 一覧へ戻る</pre>
<h3>コラム（/column/）</h3><pre>[一覧] ページタイトル ／ 分類の切り替え（すべて・助成金・就業規則・労働時間・残業代・法改正・その他）／ 記事カード（日付・分類・タイトル・抜粋）／ ページ送り
[詳細] 分類・日付・タイトル・投稿者 ／ 本文 ／ 関連するサービスへのリンク ／ 関連記事 ／ お問い合わせへの導線</pre>
<h3>確認・完了（/contact/confirm/、/contact/thanks/）</h3><pre>[確認] 手順 ／ 入力内容の一覧 ／ 修正するボタン ／ 送信するボタン
[完了] 手順 ／ 送信完了のメッセージ ／ 自動返信メールのご案内 ／ TOPへ戻る</pre>
<h3>プライバシーポリシー（/privacy/）</h3><pre>[ページタイトル] ／ 個人情報の取得項目 ／ 利用目的 ／ 第三者への提供 ／ 開示等の請求窓口 ／ 制定日</pre>

<h2>6. ご確認いただきたいこと</h2>
<table><tr><th>#</th><th>内容</th></tr>
<tr><td>1</td><td>ページの構成と名称（「1. サイトマップ」）に、過不足はないか</td></tr>
<tr><td>2</td><td>TOPの内容と順番（「3. TOP」）で、伝えたいことが、優先して伝わるか</td></tr>
<tr><td>3</td><td>お問い合わせへの導線（ボタン・電話番号の位置）は、分かりやすいか</td></tr>
<tr><td>4</td><td>ご要望・修正のご希望があれば、ご連絡ください</td></tr></table>
<p class="cap">ご確認期限：2026年12月9日（水）18:00（デザイン案・文章案は、12月10日（木）にご提出します）</p>
</body></html>"""
(OUT / "sitemap-wireframe.html").write_text(html, encoding="utf-8")
print("built")
