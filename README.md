# 今北商店街

古のネットミームを、日常の仕事に使える13のスキルに。CodexとClaude Codeで同じスキル本文を使います。課金・外部サービス・鍵・独自MCP・フックはありません。スキルはユーザーの許可を拡張しません。

- **読む・調べる** (`meme-reading`)：今北産業、kwsk、ソースはよ、な、なんだってー!?
- **開発・引き継ぐ** (`meme-developer`)：このスレッドは1000を超えました、半年ROMれ、既出、そんな装備で大丈夫か？、ぬるぽ → ガッ
- **書く・整理する** (`meme-writing`)：もちつけ、画像も貼らずにスレ立てとな？、誰得、ここはお前の日記帳じゃねえ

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

## 構成・追加方法

- `.agents/plugins/marketplace.json` はCodex用、`.claude-plugin/marketplace.json` はClaude Code用です。
- 各パックの `skills/<slug>/SKILL.md` が共通のスキル本文です。パック追加時は両方の索引を更新してください。
- `skills-data.json`、`build.py`、`catalog.template.html` が生成元です。改訂は元データを編集し、`python3 build.py` で本文とカタログを再生成します。
- この手順はGitHubリポジトリを登録するもので、公式のプラグインストアへの掲載とは別です。
