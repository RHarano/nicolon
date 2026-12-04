# Googleビジネスプロフィール 自動投稿

`nicosand.com` のGBPへ「最新情報(What's new)」投稿をAPIで自動化する仕組み。
本文は創作の実績・数値を書かない方針（事実・サービス案内のみ）。画像は `img/gbp/*.jpg`（人物なし/作品例/ブランド）。

秘密情報（鍵・トークン）は `gbp/secrets/`（**gitignore済み・絶対コミットしない**）。

---

## なぜ「重い」のか（前提）
- 投稿API `mybusiness.googleapis.com`（Local Posts）は **Google承認制**。申請して許可されるまで呼べない（現状 `AUTH_PERMISSION_DENIED`）。
- 投稿は **オーナー本人のOAuth**（scope `business.manage`）が必要。サービスアカウント不可。

---

## セットアップ手順（順番に）

### A. Business Profile API の利用申請（承認待ちあり）
1. フォーム: https://developers.google.com/my-business/content/prereqs → 「Request access」
2. **GCPプロジェクト番号 `375070657051`**（projectId `nicolon-analytics-2026`）を入力して申請
3. 承認メールを待つ（数日〜）。承認後 `mybusiness.googleapis.com` が有効化可能に。

### B. OAuth同意画面（GCP Console）
1. APIとサービス → OAuth同意画面 → **外部** で作成
2. スコープに `https://www.googleapis.com/auth/business.manage` を追加
3. テストユーザーに、GBPを管理しているご自身のGoogleアカウントを追加
4. **推奨：公開（本番）にする**。テスト状態だと更新トークンが7日で失効し、定期投稿が止まるため。

### C. OAuthクライアント作成
1. 認証情報 → 認証情報を作成 → **OAuthクライアントID** → 種類「**デスクトップ**」
2. JSONをダウンロードし `gbp/secrets/client_secret.json` として保存

### D. トークン発行（ブラウザ1回）
```bash
cd gbp && . ../analytics/.venv/bin/activate
python setup_oauth.py          # ブラウザで許可 → secrets/token.json 作成
```

### E. 投稿先ロケーションを設定
```bash
python list_locations.py       # "POST PATH: accounts/XXX/locations/YYY" が出る
# それを設定ファイルに保存：
echo '{"location":"accounts/XXX/locations/YYY"}' > secrets/config.json
```

### F. 投稿テスト
```bash
python generate_post.py                 # 本文を生成（out/ に保存）
python post.py --payload out/post_*.json --dry-run   # 内容確認（未公開）
python post.py --payload out/post_*.json             # 実投稿
```

---

## 定期投稿（2通り）

### 方法1：Mac のローカル実行（launchd/cron）
`generate_post.py` → `post.py` を毎週実行。Macが起動している必要あり。

### 方法2：GitHub Actions（`.github/workflows/gbp-autopost.yml`）
リポジトリ Secrets に登録：
- `GBP_CLIENT_SECRET_JSON` … `client_secret.json` の中身
- `GBP_TOKEN_JSON` … `token.json` の中身
- `GBP_LOCATION` … `accounts/XXX/locations/YYY`

毎週自動で生成＋投稿。Secretsが無い間はスキップ（失敗しない）。
※ OAuth同意画面を「本番」にしておくこと（更新トークン失効防止）。

---

## ファイル
- `content.py` … 投稿本文テンプレート（ローテーション）
- `generate_post.py` … 次の投稿payloadを生成（認証不要）
- `post.py` … Local Post を作成（要承認＋OAuth）
- `list_locations.py` … アカウント/ロケーション一覧
- `setup_oauth.py` … トークン発行（初回のみ）
- `_auth.py` … 認証ヘルパー
