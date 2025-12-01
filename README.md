# Breadboard Rotary Macro Keyboard



ブレッドボードで作った3キー + RGBロータリーエンコーダーのコピペ専用マクロキーボード。
Raspberry Pi Pico互換ボードとKMKファームウェア使用。
コピー/ペースト/シフト + エンコーダーでカーソル/ページ移動。
プッシュでレイヤー切替 \& LED色変化（消灯/赤/緑）。


![全体像](./images/image.jpg) 



## 特徴

- コピペ作業をワンハンドでサクサク。
- エンコーダープッシュでモード切替（←→ / ↑↓ / PgUp/PgDn）。
- RGB LEDでモード表示。
- ブレッドボードだから拡張簡単。
- KMK修正: LED対応 \& エンコーダーマクロ対応。


## 必要な部品
| 部品 | 詳細 | ピン割り当て |
|------|------|-------------|
| Raspberry Pi Pico | CircuitPythonでKMK動かす | - |
| ブレッドボード | 適当なサイズでOK | - |
| タクトスイッチ x3 | 緑(SHIFT), 青(Ctrl-C), 橙(Ctrl-V) | GP2, GP3, GP4 (col), GP8 (row) |
| ロータリーエンコーダー | RGB LED内蔵型（EC12PLRGBSDVBF-D-25k-24-24c-61など）プッシュ機能あり | GP16 (A), GP17 (B), GP15 (SW), LED: GP12 (Blue), GP13 (Red), GP14 (Green) ※抵抗付き |
| 抵抗 x3 | LED用（各色チャネルに） | - |


## 組み立て手順
1. Pico(互換ボード)をブレッドボードに刺す。
2. 3つのタクトスイッチをマトリクス配線（列: GP2-4, 行: GP8）。 1行だけなのでダイオードは省略。
3. エンコーダー配線: A/B/SWをGP16/17/15。RGB LEDは共通アノードで、GP12-14に抵抗経由。
4. USB接続でテスト。


回路図: ![回路図](./images/circuit_diagram.jpg)

## ソフトウェアセットアップ
1. Raspberry Pi PicoにCircuitPython UF2をインストール（[公式](https://circuitpython.org/board/raspberry\_pi\_pico)）。
2. KMKファームウェアをlibフォルダにコピー（[KMKドキュメント](https://github.com/KMKfw/kmk_firmware/tree/main/docs/en)参照）。
3. このリポのファイルをPicoのルートにコピー（main.pyをcode.pyにリネーム）。

### 修正点
- `kmk/extensions/led.py`: \_\_init\_\_にself.brightness追加、led\_set\_keyにbrightnessパラメータ追加。
- `kmk/modules/encoder.py`: on\_move\_do/on\_button\_doにhasattr(key, 'on\_press\_macro')チェック追加でマクロ対応。

詳細: 変更画像 → [LED](./images/update_led.png), [Encoder](./images/update_encoder.png)


## 使い方
- レイヤー0 (赤): ←→移動 + SHIFT/Copy/Paste
- プッシュ → レイヤー1 (緑): ↑↓移動
- プッシュ → レイヤー2 (青): PgUp/PgDn
- さらにプッシュで0に戻る。


デモ動画: \[Xポスト](https://x.com/DragonBallEZ/status/1995040361119617220)


## 注意事項
- CircuitPython 10.0,3でテスト済み。
- KMKの公式バージョン依存あり(Commit 5a6669d使用）。
- 質問・「俺も作った！」報告はXのリプかIssuesで待ってます！
→ https://x.com/DragonBallEZ

## 謝辞
- **KMK Firmware**: https://github.com/KMKfw/kmk_firmware (GPLv3)  
- **CircuitPython**: Adafruit (MIT License)  

## ライセンス
This project is based on KMK firmware, licensed under GPLv3.
