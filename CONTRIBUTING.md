# コントリビューションガイド

このプロジェクトへのコントリビューションに感謝します！以下のガイドラインに従ってください。

## コントリビューションの方法

### バグ報告

バグを見つけた場合は、[Issues](https://github.com/yourusername/othello-game/issues)で報告してください。

**報告の際は以下を含めてください:**

- バグの明確な説明
- 再現手順
- 期待される動作
- 実際の動作
- 環境情報（OS、Pythonバージョンなど）

### 機能リクエスト

新機能の提案は[Issues](https://github.com/yourusername/othello-game/issues)で提案してください。

**提案の際は以下を含めてください:**

- 機能の説明
- ユースケース
- 実装案（可能であれば）

### プルリクエスト

プルリクエストを送信する場合は、以下のステップに従ってください：

1. **フォーク**: このリポジトリをフォークします
2. **ブランチ作成**: 機能用のブランチを作成します
   ```bash
   git checkout -b feature/AmazingFeature
   ```
3. **変更**: 変更を加えます
4. **コミット**: 変更をコミットします
   ```bash
   git commit -m 'Add some AmazingFeature'
   ```
5. **プッシュ**: ブランチをプッシュします
   ```bash
   git push origin feature/AmazingFeature
   ```
6. **プルリクエスト**: GitHub上でプルリクエストを開きます

## コーディング規約

### Python スタイルガイド

- [PEP 8](https://www.python.org/dev/peps/pep-0008/)に従ってください
- 関数には docstring を記述してください
- 型ヒントを使用することをお勧めします

### コード例

```python
def get_valid_moves(self, player: int) -> List[Tuple[int, int]]:
    """
    プレイヤーが置ける位置を全て取得する。

    Args:
        player: プレイヤー（BLACK または WHITE）

    Returns:
        置ける位置のリスト [(行, 列), ...]
    """
    valid_moves = []
    # 実装...
    return valid_moves
```

### 命名規約

- クラス名: CamelCase（例: `OthelloGame`）
- 関数名: snake_case（例: `get_valid_moves`）
- 定数: UPPER_SNAKE_CASE（例: `BOARD_SIZE`）
- プライベートメソッド: `_method_name()` で開始

## テスト

変更を加えた場合は、以下の手順でテストしてください：

```bash
# 構文チェック
python3 -m py_compile othello.py

# 実際にゲームをプレイして動作確認
python3 othello.py
```

## ドキュメント

- README.mdを更新する場合は、わかりやすく説明してください
- コード内のコメントは簡潔に保ってください
- 大きな変更の場合は、CHANGELOG.mdの作成も検討してください

## プルリクエストチェックリスト

プルリクエストを送信する前に、以下を確認してください：

- [ ] コードが PEP 8 に準拠している
- [ ] 関数に docstring がある
- [ ] ローカルで動作確認している
- [ ] 不要なコメントやデバッグコードを削除した
- [ ] コミットメッセージが明確である
- [ ] READMEが必要に応じて更新されている

## ブランチ命名規約

- 機能追加: `feature/feature-name`
- バグ修正: `bugfix/bug-name`
- ホットフィックス: `hotfix/hotfix-name`
- ドキュメント: `docs/doc-name`

## コミットメッセージ規約

```
タイプ: 簡潔な説明

詳細な説明（必要に応じて）

フッタ（必要に応じて）
```

### タイプ

- `feat`: 新しい機能
- `fix`: バグ修正
- `docs`: ドキュメント変更
- `style`: コード整形（機能変更なし）
- `refactor`: リファクタリング
- `test`: テスト追加
- `chore`: 他の変更

### 例

```
feat: ミニマックス法にアルファベータ枝刈りを追加

AIの探索速度を大幅に改善するため、アルファベータ枝刈りを実装しました。
これにより、同じ探索深さでより多くの局面を評価できるようになります。
```

## 行動規範

このプロジェクトに参加する際は、以下の行動規範に同意してください：

- お互いを尊重する
- 建設的なフィードバックを提供する
- ハラスメント、差別、いじめは認めない
- 異なる意見を歓迎する

## ご質問

ご質問がある場合は、[Issues](https://github.com/yourusername/othello-game/issues)で質問してください。

---

このプロジェクトへのコントリビューションをお待ちしています！
