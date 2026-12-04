# -*- coding: utf-8 -*-
"""Post content pool for Google Business Profile.

Each template is a "What's new" post. summary は創作の実績・数値を書かない方針
（本物の事実・サービス説明・案内のみ）。画像は img/gbp/*.jpg（人物なし/作品例/ブランド）。
CTA url はサイト内の該当ページへ。
"""

SITE = "https://nicosand.com"
IMG = f"{SITE}/img/gbp"

# theme ごとの投稿テンプレート（ローテーションで順番に使う）
POSTS = [
    {
        "theme": "corporate",
        "summary": (
            "【企業・法人イベントに出張サンドアート】\n"
            "社内イベント・周年記念・福利厚生・懇親会に、準備不要の体験型ワークショップはいかがですか？"
            "講師が材料一式を持参し、企画・準備・進行・片付けまで対応。3歳〜ご高齢の方まで、誰でも必ず作品が完成します。"
            "福岡・博多を拠点に全国へ出張、遠方はオンラインも。見積書・請求書にも対応しています。"
        ),
        "cta": ("LEARN_MORE", f"{SITE}/event/"),
        "image": f"{IMG}/gbp-corporate.jpg",
    },
    {
        "theme": "workshop",
        "summary": (
            "【サンドアート出張ワークショップ】\n"
            "色とりどりの砂を器に重ねて、世界にひとつの作品づくり。失敗がなく、小さなお子さまからご年配の方まで楽しめます。"
            "準備・片付けは講師におまかせ。イベント・施設・ご家族の集まりに出張します。お気軽にご相談ください。"
        ),
        "cta": ("LEARN_MORE", f"{SITE}/workshop/"),
        "image": f"{IMG}/gbp-process.jpg",
    },
    {
        "theme": "welfare",
        "summary": (
            "【高齢者施設・福祉施設でのレクリエーションに】\n"
            "座ったまま短時間で楽しめるサンドアート。好きな色を選んで砂を重ねるだけで、どなたでも作品が仕上がります。"
            "車椅子の方もご参加いただけます。施設へ出張し、材料の準備から片付けまで対応します。"
        ),
        "cta": ("LEARN_MORE", f"{SITE}/event/"),
        "image": f"{IMG}/gbp-welfare.jpg",
    },
    {
        "theme": "works",
        "summary": (
            "【作品のご紹介】\n"
            "同じ材料でも、選ぶ色や重ね方で一人ひとり違う表情に。完成した作品はそのままお持ち帰りいただけます。"
            "お部屋に飾ったり、贈りものにも。体験のご予約・出張のご相談はお気軽にどうぞ。"
        ),
        "cta": ("LEARN_MORE", f"{SITE}/gallery/"),
        "image": f"{IMG}/gbp-works-1.jpg",
    },
    {
        "theme": "shopping",
        "summary": (
            "【商業施設・住宅展示場の集客イベントに】\n"
            "ご家族で楽しめる体験ブースをお探しの担当者様へ。色鮮やかな作品見本が目を引き、小さなお子さまも夢中に。"
            "設営から運営までおまかせください。福岡・博多から全国へ出張します。"
        ),
        "cta": ("LEARN_MORE", f"{SITE}/event/"),
        "image": f"{IMG}/gbp-works-2.jpg",
    },
    {
        "theme": "order",
        "summary": (
            "【オーダーメイド・ギフトのサンドアート】\n"
            "記念日や贈りものに、名前や好きな色を取り入れた世界にひとつの作品をお作りします。"
            "周年記念のノベルティや式典の記念品のご相談も承ります。"
        ),
        "cta": ("LEARN_MORE", f"{SITE}/order/"),
        "image": f"{IMG}/gbp-brand.jpg",
    },
]
