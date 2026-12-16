## 1. コミットルール

### 1.1 コミットメッセージの形式

コミットメッセージは、以下の形式とする。

`<type>: <message>`

### 1.2 コミット種別

| Type | 説明 |
|---|---|
| `contest` | AtCoderのコンテストに参加して解答を追加する |
| `review` | 解説・他者の解答・AIなどを参考にして、過去に解いた問題を解き直す |
| `solve` | コンテスト外で新しい問題を解く |
| `docs` | ドキュメントを変更する |
| `chore` | その他の管理・メンテナンスを行う |

### 1.3 コミットメッセージの例

- `contest: ABC430`
- `review: ABC400 A`
- `solve: ABC420 B`
- `fix: ABC420 B`
- `docs: update RULES.md`
- `chore: organize directories`