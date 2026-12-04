# nicolon analytics 連携

GA4（`G-7KTL7G6EMJ`）と Search Console（nicosand.com）を API で読み、
SEO・企業導線の改善を実データで行うためのツール群。

認証情報・鍵・venv は **すべて git 管理外**（`.gitignore` 済み）。

## セットアップ（初回のみ・あなたのターミナルで実行）

**重要：nicosand.com の GA4 と Search Console を管理している Google アカウント**で
ログインすること（勤務先アカウントではなく、サイト運営用の個人アカウントのはず）。

```bash
# 1) gcloud に正しい Google アカウントでログイン（ブラウザが開く）
gcloud auth login

# 2) API 用の GCP プロジェクトを用意（無料。課金不要）
gcloud projects create nicolon-analytics --name="nicolon analytics" || true
gcloud config set project nicolon-analytics

# 3) 必要な API を有効化
gcloud services enable analyticsdata.googleapis.com analyticsadmin.googleapis.com searchconsole.googleapis.com

# 4) 分析用の読み取り権限で ADC を作成（ブラウザが開く）
gcloud auth application-default login \
  --scopes=openid,https://www.googleapis.com/auth/analytics.readonly,https://www.googleapis.com/auth/webmasters.readonly

# 5) ADC のクォータプロジェクトを設定
gcloud auth application-default set-quota-project nicolon-analytics
```

> 代替：サービスアカウント方式を使う場合は、鍵 JSON を `analytics/secrets/` に置くだけ。
> その SA のメールアドレスを GA4（プロパティのアクセス管理→閲覧者）と
> Search Console（設定→ユーザーと権限）に追加する。

## 実行

```bash
cd analytics && . .venv/bin/activate

python discover.py                         # 接続確認＆GA4プロパティID発見
python gsc_report.py --days 90             # Search Console：クエリ/ページ/企業KW
python ga4_report.py --property <ID> --days 90   # GA4：流入/LP/event導線/CV
```
