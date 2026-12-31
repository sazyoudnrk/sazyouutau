# 砂上天獄

UTAU・MYCOE配布サイト（旧 nanashie.wixsite.com/sazyouutau）

公開URL: https://sazyoudnrk.github.io/sazyouutau/

## 更新のしかた

`index.html` の `<script>` 冒頭にあるデータを書き換えればページに反映されます。

| データ | 中身 | 追加する場所 |
|---|---|---|
| `HISTORY` | 更新履歴 | 先頭（新しいものが上） |
| `WORKS` | 作品ページの動画（`orig`＝オリジナル曲、`cover`＝カバー） | それぞれの先頭（新しいものが上）。`url` にYouTube / X / SoundCloud / ニコニコのURLを入れると埋め込みになる |
| `FAN_COVERS` | 作っていただいたカバー | `{title:'…', url:'…'}` を追加 |
| `GALLERY` | 絵 | 先頭に `'img/gallery/ファイル名'` を追加（上に表示される） |

## 画像・音声の置き場所

リポジトリに無いあいだは、画像はWixのものを表示し、試聴は「準備中」と表示します。下の名前でアップロードすると、コードを触らずにそちらへ切り替わります。

```
img/
  tototo.png        注寝ととと 立ち絵（ホーム・詳細）
  tototo_en.webp    注寝ととと 英語版の立ち絵（詳細ページのENボタン）
  top/              トップのスライド画像（index.html の HERO に並べた順に表示）
    top2.webp       手を差し出すととと
    top3.webp       夕焼けの海辺
  tototo_icon.png   注寝ととと UTAUページの四角いアイコン
  toto.png          注与とと 立ち絵
  toto_icon.png     注与とと MYCOEページの四角いアイコン
  gallery/
    g01.png 〜 g21.png / .jpg   絵ページ（現在の並び順。拡張子は元と同じ）
audio/
  tototo_en_v111.mp3  注寝ととと 英語v1.11 試聴（Daisy Bell。OpenUtauで書き出し）
  tototo_en_v110.mp3  注寝ととと 英語v1.10 試聴（Daisy Bell）
  tototo_ja_v121.mp3  注寝ととと 日本語v1.21 試聴（君の席。UTAUページと詳細ページ上部にも使用）
  tototo_ja_v120.mp3  v1.20 試聴
  tototo_ja_v110.mp3  v1.10・v1.11 試聴（録音・原音設定が同じため共通）
  tototo_ja_v100.mp3  v1.00 試聴
  toto_1.mp3        注与とと 試聴1（MYCOE・詳細ページ）
  toto_2.mp3        試聴2
  toto_3.mp3        試聴3
```

## 歌わせる（#sing）

[@onjmin/koe](https://github.com/onjmin/koe)（WORLDボコーダ / OpenUtau worldline）でブラウザ上で注寝とととを歌わせるページ。

- 声は「声」の欄で選べる。一覧は `index.html` の `VOICES`（最初のものが初期設定）。ダウンロードで配布中の版だけを載せる
  | ファイル | 中身 |
  |---|---|
  | `voice/tototo_ja_v121.koe` | 日本語 連続音 v1.21（v1.20から、母音の頭がずれていた17音の原音設定を直したもの。1016音素） |
  | `voice/tototo_ja_v120.koe` | 日本語 連続音 v1.20（wavはv1.12、原音設定は調整版 JA 1.2。息1は26/12/30に作り直したもの。1016音素。最新版だけにするため一覧から外した） |
  | `voice/tototo.koe` | 日本語 連続音 v1.11（1017音素。配布終了のため一覧から外した） |
  | `voice/tototo_en_v111.koe` | 英語 VCCV v1.11（v1.10から、s・shの子音の長さ、fa・fE・fOなどのfの音量と範囲を直したもの。3423音素） |
  | `voice/tototo_en_v110.koe` | 英語 VCCV v1.10（wavはv1.00、原音設定は調整版 EN 1.1。3423音素。配布終了のため一覧から外した） |
  - 作り方: `python3 tools/pack_koe.py <wavのフォルダ> <oto.iniのフォルダ> <出力.koe>`（numpy・scipyが必要）。GitHubは1ファイル100MBまで
- 歌わせる ver 1.3：声の選択、英語の歌唱に対応
- 日本語：歌詞はふつうに入力→「連続音にして歌う」で連続音化して再生
- 英語：音符に英単語を入れる。`+`＝次の音節、`ー`＝伸ばし、`[d A z E]`＝CZ式の発音記号、`b&`や`?be`＝音源の音を直接指定。ひらがなも可
  - 発音辞書: `data/en-dict.txt`（CMU Pronouncing Dictionary を CZ式に変換。`tools/make_dict.mjs`）
  - つなぎ方は OpenUtau の English VCCV Phonemizer（MIT）を参考にした `index.html` の `EN`
- サンプル曲「Daisy Bell」（Harry Dacre、1892年）は、読み込むと声が英語に切り替わる
- ライブラリ本体と worldline は jsDelivr の `@onjmin/koe@1.0.11` から読み込む
- 作った曲は見た人のブラウザ（localStorage）に保存される
- 読み込み：UST / USTX（OpenUtau、js-yaml を cdnjs から読み込み）/ MIDI（歌詞イベント FF05 対応）。保存：UST / USTX / MIDI / WAV
- 音の変わり目は、つなぎ（前の母音）の間は前の音の高さを保ち、拍の45ms前〜35ms後で次の音へ移る
- サンプル曲は「君の席」（作者本人の曲・テンポ170・先頭の無音は削除）。`index.html` の `SAMPLES`（歌詞・長さ・音程を `;` でつないだ文字列 `KIMI`）
- 歌詞はひらがなで持ち、表示・UST保存では前の音符とのつながりから連続音のエイリアス（`- さ` `a く` …）にする

## ページ

`#home` `#utau` `#terms` `#tototo` `#ust` `#sing` `#mycoe` `#toto` `#works` `#gallery`
