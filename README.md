# 今北商店街

古のネットミームを、日常の仕事に使える14のスキルに。CodexとClaude Codeで同じスキル本文を使います。課金・外部サービス・鍵・独自MCP・フックはありません。スキルはユーザーの許可を拡張しません。

- **読む・調べる** (`meme-reading`)：今北産業、kwsk、ソースはよ、な、なんだってー!?
- **開発・引き継ぐ** (`meme-developer`)：このスレッドは1000を超えました、半年ROMれ、既出、そんな装備で大丈夫か？、ぬるぽ → ガッ
- **書く・整理する** (`meme-writing`)：もちつけ、画像も貼らずにスレ立てとな？、誰得、ここはお前の日記帳じゃねえ、それスレチじゃね？

`catalog.html` はブラウザで直接開けるカタログです。

## Codex

1. ターミナルで `codex plugin marketplace add mitsugogo/imakita-marketplace` を実行。ZIPのダウンロードや事前のクローンは不要です。
2. ChatGPTデスクトップアプリを再起動し、Codexのプラグイン一覧で「今北商店街」を選び、使いたいパックをインストール。
3. 新しいチャットでスキル選択から `imakita-sangyo` などを選ぶか、「このスレ、今北産業で」と指示。

[公式手順](https://developers.openai.com/plugins/build/plugins#add-a-marketplace-from-the-cli)

## Claude Code

ターミナルで実行：

```sh
claude plugin marketplace add mitsugogo/imakita-marketplace
claude plugin install meme-reading@imakita-marketplace
claude plugin install meme-developer@imakita-marketplace
claude plugin install meme-writing@imakita-marketplace
```

新しいセッションで `/meme-reading:imakita-sangyo` などを実行。全部入れる必要はありません。

[公式手順](https://code.claude.com/docs/en/plugins/install#add-a-marketplace)

## スキルの使い分け

- `今北産業` はラベルなしの短い3行。1行につき要点は1つだけで、情報が足りなければ無理に3行にしません。
- 1点だけ掘り下げるなら `kwsk`、出典を確かめるなら `ソースはよ`、別のチャットへ引き継ぐなら `このスレッドは1000を超えました`。
- AIの回答が知りたいことからずれたら `誰得？`。短くまとめるだけではなく、元の質問から考え直して答えます。
- 別のチャット向けのメッセージをここに送ったようなら `それスレチじゃね？`。AIが誤送信かをそっと確認します。
- ミームの用法は [ニコニコ大百科「今北産業」](https://dic.nicovideo.jp/a/今北産業)、[「kwsk」](https://dic.nicovideo.jp/a/kwsk)、[「ぬるぽ」](https://dic.nicovideo.jp/a/ぬるぽ) などを参考にしています。[『エルシャダイ』公式](https://elshaddai.jp/)と[講談社の『MMR』紹介](https://news.kodansha.co.jp/comics/20160316_c01)も参照。スキルの用途は仕事向けにアレンジしています。

## 構成・追加方法

- `.agents/plugins/marketplace.json` はCodex用、`.claude-plugin/marketplace.json` はClaude Code用です。
- 各パックの `skills/<slug>/SKILL.md` が共通のスキル本文です。パック追加時は両方の索引を更新してください。
- `skills-data.json`、`build.py`、`catalog.template.html` が生成元です。改訂は元データを編集し、`python3 build.py` で本文とカタログを再生成します。
- 発動条件を変更したら、`python3 -m unittest discover -s tests` で生成結果と評価ケースの網羅性を確認してください。実際の発動を試す手順は [発動テスト](tests/README.md) にあります。
- この手順はGitHubリポジトリを登録するもので、公式のプラグインストアへの掲載とは別です。
