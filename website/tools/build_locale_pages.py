#!/usr/bin/env python3
"""Generate the Japanese, Korean and Traditional Chinese home pages from the
English home page (website/index.html).

Usage:
    python3 website/tools/build_locale_pages.py

Outputs:
    website/ja/index.html
    website/ko/index.html
    website/zh-Hant/index.html

If the English home page structure changes, update the replacement strings in
this script and re-run. Support / privacy / licenses pages stay English +
Simplified Chinese only.
"""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATE = os.path.join(ROOT, 'index.html')

# Strings that appear verbatim in website/index.html.
EN = {
    'html_lang': '<html lang="en">',
    'title': 'InkGrid (墨格) — Chinese Handwriting &amp; Stroke Order App',
    'meta_desc': 'InkGrid (墨格) is a native iOS &amp; iPadOS app for learning Chinese handwriting: animated stroke order, Apple Pencil tracing, printable A4 copybooks, HSK 3.0 and primary-school lists, and an optional local AI &amp; MCP bridge. Offline, private, no ads.',
    'canonical': '<link rel="canonical" href="__SITE_BASE__/">',
    'og_title': '<meta property="og:title" content="InkGrid (墨格) — Master Every Chinese Stroke">',
    'og_desc': '<meta property="og:description" content="Guided stroke order animations, Apple Pencil tracing, printable A4 copybooks, and seamless AI MCP integration.">',
    'og_url': '<meta property="og:url" content="__SITE_BASE__/">',
    'og_image': '<meta property="og:image" content="__SITE_BASE__/assets/og-en.png">',
    'og_alt': '<meta property="og:image:alt" content="InkGrid (墨格) — Chinese handwriting practice app for iPhone and iPad">',
    'tw_title': '<meta name="twitter:title" content="InkGrid (墨格) — Master Every Chinese Stroke">',
    'tw_desc': '<meta name="twitter:description" content="Guided stroke order animations, Apple Pencil tracing, printable A4 copybooks, and seamless AI MCP integration.">',
    'tw_image': '<meta name="twitter:image" content="__SITE_BASE__/assets/og-en.png">',
    'desc_long': 'InkGrid (墨格) is a native iOS and iPadOS Chinese handwriting practice app with animated stroke order, Apple Pencil tracing, printable A4 copybooks (Tian Zi Ge and Mi Zi Ge), HSK 3.0 and primary-school character lists, and an optional local AI & MCP bridge. It works offline, has no ads, requires no account and collects no data.',
    'inlang_website': '      "inLanguage": [\n        "en",\n        "zh-CN"\n      ],',
    'app_url': '      "url": "__SITE_BASE__/",\n      "image": "__SITE_BASE__/assets/icon-1024.png",',
    'offer_desc': '"description": "Free download with optional InkGrid Pro auto-renewable subscription (monthly or yearly) or one-time lifetime purchase via Apple In-App Purchase."',
    'feature_list': '''      "featureList": [
        "Animated stroke order and stroke data for 9,000+ Chinese characters",
        "Low-latency Apple Pencil and finger tracing",
        "Printable A4 vector copybook PDFs in Tian Zi Ge, Mi Zi Ge and blank grids, with optional Pinyin",
        "HSK 3.0 levels 1–9 and primary-school curricula, custom lists and a mistake book",
        "Optional local AI & MCP bridge for Claude Desktop, Cursor and MCP-compatible assistants",
        "Works offline; no ads, no trackers, no account required"
      ],''',
    'aria_nav': 'aria-label="Primary navigation"',
    'nav_features': '<a href="#features">Features</a>',
    'nav_copybook': '<a href="#copybook">A4 Copybook</a>',
    'nav_ai': '<a href="#ai-mcp">AI &amp; MCP</a>',
    'nav_support': '<a href="#support">Support</a>',
    'download_btn': 'data-app-store>Download</a>',
    'badge': '100% Native SwiftUI · Offline Ready',
    'h1': 'Master Every Chinese Stroke with Ink &amp; Precision',
    'hero_sub': 'Guided stroke order animations, Apple Pencil tracing, printable A4 copybooks, and seamless AI MCP integration.',
    'badge_line1': '\n              Download on the\n',
    'btn_demo': 'Watch Demo',
    'device_pill': '</svg>\n                  Tian Zi Ge\n',
    'device_aria': 'aria-label="iPad displaying character 汉 in a Tian Zi Ge grid"',
    'features_h2': 'Crafted for Deliberate Practice',
    'features_p': 'Every tool you need from first stroke to printable A4 copybooks.',
    'c1_title': '120Hz Native Stroke Engine',
    'c1_p': 'Zero-latency Apple Pencil ink physics with step-by-step stroke order guidance.',
    'c2_title': 'Instant A4 Copybook PDFs',
    'c2_p': 'Export crisp vector Tian Zi Ge or Mi Zi Ge sheets with Pinyin and trace guides.',
    'sheet_title': 'My Practice Sheet',
    'c3_title': 'AI &amp; MCP Bridge',
    'c3_p': 'Pair Claude Desktop or Cursor over local Wi-Fi to generate custom lists and copybooks.',
    'c4_title': 'Zero Ads · 100% Private',
    'c4_p': 'Your practice history, custom lists, and local MCP server stay strictly on your devices.',
    'privacy_title': 'On-Device Storage',
    'privacy_sub': 'No trackers, no cloud lock-in, works offline.',
    'about_h2': 'About InkGrid',
    'about_p': 'InkGrid (墨格) is a native Chinese handwriting practice app for iPhone and iPad. It combines animated stroke order, Apple Pencil tracing, printable A4 copybooks and an optional local MCP bridge for AI assistants — all working offline, with no ads and no account.',
    'fact_platform_dt': '<dt>Platform</dt><dd>iPhone and iPad · iOS / iPadOS 17.0 or later · 100% native SwiftUI</dd>',
    'fact_pricing_dt': '<dt>Pricing</dt><dd>Free download · Pro via monthly or yearly subscription, or a one-time lifetime purchase</dd>',
    'fact_lang_dt': '<dt>Languages</dt><dd>English, Simplified Chinese, Traditional Chinese, Japanese and Korean interfaces</dd>',
    'fact_privacy_dt': '<dt>Privacy</dt><dd>No data collection, no ads, no trackers; practice data stays on your device</dd>',
    'fact_content_dt': '<dt>Content</dt><dd>HSK 3.0 levels 1–9 and primary-school curricula; stroke data for 9,000+ characters</dd>',
    'fact_ai_dt': '<dt>AI &amp; MCP</dt><dd>Optional Pro bridge for Claude Desktop, Cursor and any MCP-compatible client over local Wi-Fi</dd>',
    'footer_brand': 'InkGrid (墨格) · Crafted for iOS &amp; iPadOS',
    'footer_privacy': '<a href="privacy.html">Privacy Policy</a>',
    'footer_support': '<a href="support.html">Support &amp; MCP Guide</a>',
    'footer_licenses': '<a href="licenses.html">Open Source Licenses</a>',
}

LOCALES = {
    'ja': {
        'lang': 'ja', 'og_locale': 'ja_JP', 'og_image': 'og-ja.png', 'prefix': '../', 'code': 'ja',
        'strings': {
            'html_lang': '<html lang="ja">',
            'title': 'InkGrid（墨格）— 中国語の漢字筆順・書き取り練習アプリ',
            'meta_desc': 'InkGrid（墨格）は iPhone・iPad 向けのネイティブ中国語漢字練習アプリ。筆順アニメーション、Apple Pencil でのなぞり書き、印刷できる A4 練習帳、HSK 3.0・小学漢字の単語リスト、ローカル AI・MCP ブリッジを備えています。オフライン対応・広告なし・プライバシー重視。',
            'og_title': '<meta property="og:title" content="InkGrid（墨格）— 一画ずつ、美しく書く">',
            'og_desc': '<meta property="og:description" content="筆順アニメーション、Apple Pencil でのなぞり書き、印刷できる A4 練習帳、そしてシームレスな AI・MCP 連携。">',
            'og_alt': '<meta property="og:image:alt" content="InkGrid（墨格）— iPhone・iPad 向け中国語漢字練習アプリ">',
            'tw_title': '<meta name="twitter:title" content="InkGrid（墨格）— 一画ずつ、美しく書く">',
            'tw_desc': '<meta name="twitter:description" content="筆順アニメーション、Apple Pencil でのなぞり書き、印刷できる A4 練習帳、そしてシームレスな AI・MCP 連携。">',
            'desc_long': 'InkGrid（墨格）は iPhone・iPad 向けのネイティブ中国語漢字練習アプリです。筆順アニメーション、Apple Pencil でのなぞり書き、印刷できる A4 練習帳（田字格・米字格）、HSK 3.0 と小学漢字の単語リスト、オプションのローカル AI・MCP ブリッジを備えています。オフラインで動作し、広告なし、アカウント不要、データを収集しません。',
            'offer_desc': '"description": "無料ダウンロード。InkGrid Pro は月額・年額の自動更新サブスクリプション、または一回限りの買い切り（Apple の App 内課金）でご利用いただけます。"',
            'feature_list': '''      "featureList": [
        "9,000 字以上の漢字の筆順アニメーションと筆順データ",
        "低遅延の Apple Pencil・指でのなぞり書き",
        "田字格・米字格・方眼の印刷用 A4 ベクター練習帳 PDF（ピンイン表示に対応）",
        "HSK 3.0 1〜9 級と小学漢字の単語リスト、カスタムリスト、間違いノート",
        "Claude Desktop・Cursor などの MCP クライアント向けローカル AI・MCP ブリッジ",
        "オフライン動作、広告なし、トラッカーなし、アカウント不要"
      ],''',
            'aria_nav': 'aria-label="メインナビゲーション"',
            'nav_features': '<a href="#features">機能</a>',
            'nav_copybook': '<a href="#copybook">A4 練習帳</a>',
            'nav_ai': '<a href="#ai-mcp">AI・MCP</a>',
            'nav_support': '<a href="#support">サポート</a>',
            'download_btn': 'data-app-store>ダウンロード</a>',
            'badge': '100% ネイティブ SwiftUI · オフライン対応',
            'h1': '一画ずつ、美しく書く',
            'hero_sub': '筆順アニメーション、Apple Pencil でのなぞり書き、印刷できる A4 練習帳、そしてシームレスな AI・MCP 連携。',
            'badge_line1': '\n              App Store から\n',
            'btn_demo': '機能を見る',
            'device_pill': '</svg>\n                  田字格\n',
            'device_aria': 'aria-label="田字格に漢字の「汉」を表示した iPad"',
            'features_h2': '本格的な練習のために丁寧に設計',
            'features_p': '最初の一画から印刷できる A4 練習帳まで、必要な機能をすべて。',
            'c1_title': '120Hz ネイティブ筆跡エンジン',
            'c1_p': '低遅延の Apple Pencil インクと、ステップごとの筆順ガイド。',
            'c2_title': 'A4 練習帳 PDF をワンタップで作成',
            'c2_p': 'ベクターの田字格・米字格を、ピンインとなぞり書きガイド付きで書き出し。',
            'sheet_title': 'マイ練習帳',
            'c3_title': 'AI・MCP ブリッジ',
            'c3_p': 'ローカル Wi-Fi で Claude Desktop や Cursor と接続し、オリジナルの単語リストと練習帳を作成。',
            'c4_title': '広告ゼロ · 100% プライベート',
            'c4_p': '練習履歴、カスタムリスト、ローカル MCP サーバーは、すべてお使いのデバイス内に保存されます。',
            'privacy_title': 'デバイス内に保存',
            'privacy_sub': 'トラッカーなし、クラウド依存なし、オフラインで動作。',
            'about_h2': 'InkGrid について',
            'about_p': 'InkGrid（墨格）は iPhone・iPad 向けのネイティブ中国語漢字練習アプリ。筆順アニメーション、Apple Pencil でのなぞり書き、印刷できる A4 練習帳、AI アシスタント向けのローカル MCP ブリッジをひとつにまとめました。すべてオフラインで動作し、広告もアカウントも不要です。',
            'fact_platform_dt': '<dt>プラットフォーム</dt><dd>iPhone・iPad · iOS / iPadOS 17.0 以降 · 100% ネイティブ SwiftUI</dd>',
            'fact_pricing_dt': '<dt>価格</dt><dd>無料ダウンロード · Pro は月額／年額サブスクリプションまたは一回限りの買い切り</dd>',
            'fact_lang_dt': '<dt>言語</dt><dd>英語、簡体字中国語、繁体字中国語、日本語、韓国語</dd>',
            'fact_privacy_dt': '<dt>プライバシー</dt><dd>データ収集なし、広告なし、トラッカーなし。練習データはデバイス内に保存</dd>',
            'fact_content_dt': '<dt>コンテンツ</dt><dd>HSK 3.0 1〜9 級と小学漢字の単語リスト。9,000 字以上の筆順データ</dd>',
            'fact_ai_dt': '<dt>AI・MCP</dt><dd>Claude Desktop、Cursor などの MCP クライアントにローカル Wi-Fi で接続できる Pro 向けオプション</dd>',
            'footer_brand': 'InkGrid（墨格）· iOS と iPadOS のために丁寧に設計',
            'footer_privacy': '<a href="../privacy.html">プライバシーポリシー</a>',
            'footer_support': '<a href="../support.html">サポート・MCP ガイド</a>',
            'footer_licenses': '<a href="../licenses.html">オープンソースライセンス</a>',
        },
    },
    'ko': {
        'lang': 'ko', 'og_locale': 'ko_KR', 'og_image': 'og-ko.png', 'prefix': '../', 'code': 'ko',
        'strings': {
            'html_lang': '<html lang="ko">',
            'title': 'InkGrid(墨格) — 중국어 한자 필순·따라쓰기 학습 앱',
            'meta_desc': 'InkGrid(墨格)는 iPhone·iPad용 네이티브 중국어 한자 쓰기 학습 앱입니다. 필순 애니메이션, Apple Pencil 따라쓰기, 인쇄용 A4 연습장 PDF, HSK 3.0 및 초등 한자 어휘, 로컬 AI·MCP 브리지를 제공합니다. 오프라인 지원, 광고 없음, 개인정보 보호.',
            'og_title': '<meta property="og:title" content="InkGrid(墨格) — 한 획 한 획 바르게">',
            'og_desc': '<meta property="og:description" content="필순 애니메이션 안내, Apple Pencil 따라쓰기, 인쇄용 A4 연습장, 그리고 매끄러운 AI·MCP 연동.">',
            'og_alt': '<meta property="og:image:alt" content="InkGrid(墨格) — iPhone·iPad용 중국어 한자 쓰기 학습 앱">',
            'tw_title': '<meta name="twitter:title" content="InkGrid(墨格) — 한 획 한 획 바르게">',
            'tw_desc': '<meta name="twitter:description" content="필순 애니메이션 안내, Apple Pencil 따라쓰기, 인쇄용 A4 연습장, 그리고 매끄러운 AI·MCP 연동.">',
            'desc_long': 'InkGrid(墨格)는 iPhone·iPad용 네이티브 중국어 한자 쓰기 학습 앱입니다. 필순 애니메이션, Apple Pencil 따라쓰기, 인쇄용 A4 연습장(田字格·米字格), HSK 3.0 및 초등 한자 어휘, 선택형 로컬 AI·MCP 브리지를 제공합니다. 오프라인으로 동작하며 광고가 없고 계정이 필요 없으며 데이터를 수집하지 않습니다.',
            'offer_desc': '"description": "무료 다운로드. InkGrid Pro는 월간·연간 자동 갱신 구독 또는 평생 구매(Apple 인앱 결제)로 이용할 수 있습니다."',
            'feature_list': '''      "featureList": [
        "9,000자 이상 한자의 필순 애니메이션과 필순 데이터",
        "저지연 Apple Pencil 및 손가락 따라쓰기",
        "田字格·米字格·빈 격자의 인쇄용 A4 벡터 연습장 PDF(병음 표시 지원)",
        "HSK 3.0 1~9급과 초등 한자 어휘, 사용자 목록, 오답 노트",
        "Claude Desktop·Cursor 등 MCP 클라이언트를 위한 로컬 AI·MCP 브리지",
        "오프라인 동작, 광고 없음, 트래커 없음, 계정 불필요"
      ],''',
            'aria_nav': 'aria-label="기본 내비게이션"',
            'nav_features': '<a href="#features">기능</a>',
            'nav_copybook': '<a href="#copybook">A4 연습장</a>',
            'nav_ai': '<a href="#ai-mcp">AI·MCP</a>',
            'nav_support': '<a href="#support">지원</a>',
            'download_btn': 'data-app-store>다운로드</a>',
            'badge': '100% 네이티브 SwiftUI · 오프라인 지원',
            'h1': '한 획 한 획 바르게',
            'hero_sub': '필순 애니메이션 안내, Apple Pencil 따라쓰기, 인쇄용 A4 연습장, 그리고 매끄러운 AI·MCP 연동.',
            'badge_line1': '\n              App Store에서\n',
            'btn_demo': '기능 보기',
            'device_pill': '</svg>\n                  田字格\n',
            'device_aria': 'aria-label="田字格에 한자 汉을 표시한 iPad"',
            'features_h2': '집중 연습을 위해 정성껏 설계',
            'features_p': '첫 획부터 인쇄용 A4 연습장까지 필요한 모든 도구를 담았습니다.',
            'c1_title': '120Hz 네이티브 필적 엔진',
            'c1_p': '저지연 Apple Pencil 잉크와 단계별 필순 안내.',
            'c2_title': 'A4 연습장 PDF 즉시 생성',
            'c2_p': '병음과 따라쓰기 가이드를 포함한 벡터 田字格·米字格 시트 내보내기.',
            'sheet_title': '나의 연습장',
            'c3_title': 'AI·MCP 브리지',
            'c3_p': '로컬 Wi-Fi로 Claude Desktop이나 Cursor와 연결해 나만의 단어 목록과 연습장을 만드세요.',
            'c4_title': '광고 제로 · 100% 개인정보 보호',
            'c4_p': '연습 기록, 사용자 목록, 로컬 MCP 서버는 모두 기기 안에만 보관됩니다.',
            'privacy_title': '기기 내 저장',
            'privacy_sub': '트래커 없음, 클라우드 종속 없음, 오프라인 동작.',
            'about_h2': 'InkGrid 소개',
            'about_p': 'InkGrid(墨格)는 iPhone·iPad용 네이티브 중국어 한자 쓰기 학습 앱입니다. 필순 애니메이션, Apple Pencil 따라쓰기, 인쇄용 A4 연습장, AI 어시스턴트를 위한 로컬 MCP 브리지를 하나로 모았습니다. 모든 기능이 오프라인으로 동작하며 광고와 계정이 필요 없습니다.',
            'fact_platform_dt': '<dt>플랫폼</dt><dd>iPhone·iPad · iOS / iPadOS 17.0 이상 · 100% 네이티브 SwiftUI</dd>',
            'fact_pricing_dt': '<dt>가격</dt><dd>무료 다운로드 · Pro는 월간/연간 구독 또는 평생 구매</dd>',
            'fact_lang_dt': '<dt>언어</dt><dd>영어, 중국어 간체, 중국어 번체, 일본어, 한국어</dd>',
            'fact_privacy_dt': '<dt>개인정보</dt><dd>데이터 수집·광고·트래커 없음. 연습 데이터는 기기에만 저장</dd>',
            'fact_content_dt': '<dt>콘텐츠</dt><dd>HSK 3.0 1~9급 및 초등 한자 어휘. 9,000자 이상 필순 데이터</dd>',
            'fact_ai_dt': '<dt>AI·MCP</dt><dd>Claude Desktop, Cursor 등 MCP 클라이언트를 로컬 Wi-Fi로 연결하는 Pro 옵션</dd>',
            'footer_brand': 'InkGrid(墨格) · iOS와 iPadOS를 위해 정성껏 제작',
            'footer_privacy': '<a href="../privacy.html">개인정보 처리방침</a>',
            'footer_support': '<a href="../support.html">지원 및 MCP 가이드</a>',
            'footer_licenses': '<a href="../licenses.html">오픈소스 라이선스</a>',
        },
    },
    'zh-Hant': {
        'lang': 'zh-Hant', 'og_locale': 'zh_TW', 'og_image': 'og-zh-hant.png', 'prefix': '../', 'code': 'zh-Hant',
        'strings': {
            'html_lang': '<html lang="zh-Hant">',
            'title': 'InkGrid 墨格 — 漢字筆順與練字 App（iOS / iPadOS）',
            'meta_desc': 'InkGrid（墨格）是一款原生 iOS / iPadOS 漢字書寫練習應用程式：筆順動畫、Apple Pencil 臨摹、可列印的 A4 字帖、HSK 3.0 與小學 1–6 年級常用字，以及可選的本機 AI MCP 橋接。離線可用、無廣告、重視隱私。',
            'og_title': '<meta property="og:title" content="InkGrid 墨格 — 一筆一畫，寫好每一個漢字">',
            'og_desc': '<meta property="og:description" content="筆順動畫引導、Apple Pencil 臨摹、可列印的 A4 字帖，以及無縫的 AI MCP 整合。">',
            'og_alt': '<meta property="og:image:alt" content="InkGrid 墨格 — iPhone 與 iPad 漢字書寫練習應用程式">',
            'tw_title': '<meta name="twitter:title" content="InkGrid 墨格 — 一筆一畫，寫好每一個漢字">',
            'tw_desc': '<meta name="twitter:description" content="筆順動畫引導、Apple Pencil 臨摹、可列印的 A4 字帖，以及無縫的 AI MCP 整合。">',
            'desc_long': 'InkGrid（墨格）是一款專為 iPhone 與 iPad 打造的原生漢字書寫練習應用程式，提供筆順動畫、Apple Pencil 臨摹、可列印的 A4 字帖（田字格與米字格）、HSK 3.0 與小學 1–6 年級常用字，以及可選的本機 AI 與 MCP 橋接。離線可用、無廣告、無需帳號、不收集資料。',
            'offer_desc': '"description": "免費下載。InkGrid Pro 提供按月或按年自動續訂的訂閱方案，或一次買斷（Apple App 內購買）。"',
            'feature_list': '''      "featureList": [
        "9,000+ 漢字的筆順動畫與筆順資料",
        "低延遲的 Apple Pencil 與手指臨摹",
        "田字格、米字格與空白格的可列印 A4 向量字帖 PDF（可顯示拼音）",
        "HSK 3.0 1–9 級與小學 1–6 年級常用字、自建詞表與錯題本",
        "Claude Desktop、Cursor 等 MCP 用戶端適用的本機 AI 與 MCP 橋接",
        "離線可用、無廣告、無追蹤、無需帳號"
      ],''',
            'aria_nav': 'aria-label="主要導覽"',
            'nav_features': '<a href="#features">功能特色</a>',
            'nav_copybook': '<a href="#copybook">A4 字帖</a>',
            'nav_ai': '<a href="#ai-mcp">AI 與 MCP</a>',
            'nav_support': '<a href="#support">支援與說明</a>',
            'download_btn': 'data-app-store>下載</a>',
            'badge': '100% 原生 SwiftUI · 離線可用',
            'h1': '一筆一畫，寫好每一個漢字',
            'hero_sub': '筆順動畫引導、Apple Pencil 臨摹、可列印的 A4 字帖，以及無縫的 AI MCP 整合。',
            'badge_line1': '\n              立即前往\n',
            'btn_demo': '觀看示範',
            'device_pill': '</svg>\n                  田字格\n',
            'device_aria': 'aria-label="在田字格中顯示漢字「汉」的 iPad"',
            'features_h2': '為專注練習而精心打造',
            'features_p': '從第一筆到可列印的 A4 字帖，所需工具一應俱全。',
            'c1_title': '120Hz 原生筆跡引擎',
            'c1_p': '低延遲的 Apple Pencil 墨跡手感，搭配逐步筆順引導。',
            'c2_title': '一鍵產生 A4 字帖 PDF',
            'c2_p': '匯出清晰的向量田字格或米字格字帖，附拼音與描紅引導。',
            'sheet_title': '我的練習字帖',
            'c3_title': 'AI 與 MCP 橋接',
            'c3_p': '透過區域網路 Wi-Fi 連接 Claude Desktop 或 Cursor，產生專屬詞表與字帖。',
            'c4_title': '零廣告 · 100% 隱私',
            'c4_p': '練習紀錄、自建詞表與本機 MCP 服務嚴格保留在你的裝置上。',
            'privacy_title': '本機儲存',
            'privacy_sub': '無追蹤、無雲端鎖定，離線即可使用。',
            'about_h2': '關於 InkGrid',
            'about_p': 'InkGrid（墨格）是一款專為 iPhone 與 iPad 打造的原生漢字書寫練習應用程式，整合筆順動畫、Apple Pencil 臨摹、可列印的 A4 字帖與可選的本機 MCP 橋接。全部功能離線可用，無廣告、無需帳號。',
            'fact_platform_dt': '<dt>平台</dt><dd>iPhone 與 iPad · iOS / iPadOS 17.0 以上 · 100% 原生 SwiftUI</dd>',
            'fact_pricing_dt': '<dt>價格</dt><dd>免費下載 · Pro 提供按月或按年訂閱，或一次買斷</dd>',
            'fact_lang_dt': '<dt>介面語言</dt><dd>英文、簡體中文、繁體中文、日文、韓文</dd>',
            'fact_privacy_dt': '<dt>隱私</dt><dd>不收集資料、無廣告、無追蹤；練習資料僅儲存在本機</dd>',
            'fact_content_dt': '<dt>內容</dt><dd>HSK 3.0 1–9 級與小學 1–6 年級常用字；9,000+ 漢字的筆順資料</dd>',
            'fact_ai_dt': '<dt>AI 與 MCP</dt><dd>可選 Pro 橋接，透過本機 Wi-Fi 連接 Claude Desktop、Cursor 等 MCP 用戶端</dd>',
            'footer_brand': 'InkGrid（墨格）· 為 iOS 與 iPadOS 精心打造',
            'footer_privacy': '<a href="../privacy.html">隱私權政策</a>',
            'footer_support': '<a href="../support.html">支援與 MCP 指南</a>',
            'footer_licenses': '<a href="../licenses.html">開源授權</a>',
        },
    },
}

OG_LOCALES = ['en_US', 'zh_CN', 'zh_TW', 'ja_JP', 'ko_KR']
LANG_LABELS = {'en': 'English', 'zh-CN': '简体中文', 'zh-Hant': '繁體中文', 'ja': '日本語', 'ko': '한국어'}
LANG_PATHS = {'en': '', 'zh-CN': 'zh/', 'zh-Hant': 'zh-Hant/', 'ja': 'ja/', 'ko': 'ko/'}


def lang_menu(prefix, current):
    lines = ['<details class="lang-menu">',
             f'  <summary class="lang-toggle" aria-label="Language">{LANG_LABELS[current]}</summary>',
             '  <div class="lang-menu-list">']
    for code in ['en', 'zh-CN', 'zh-Hant', 'ja', 'ko']:
        href = prefix + LANG_PATHS[code] if LANG_PATHS[code] else (prefix or './')
        cur = ' aria-current="true"' if code == current else ''
        lines.append(f'    <a href="{href}" hreflang="{code}" lang="{code}"{cur}>{LANG_LABELS[code]}</a>')
    lines.append('  </div>')
    lines.append('</details>')
    return '\n        '.join(lines)


def build(locale, meta, template):
    s = template
    tr = dict(EN)
    tr.update(meta['strings'])

    def rep(old_key, new_text):
        nonlocal s
        old = EN[old_key]
        assert old in s, f'{locale}: missing template string for {old_key}'
        s = s.replace(old, new_text)

    url = f'__SITE_BASE__/{locale}/'
    for key in ['title', 'meta_desc', 'og_title', 'og_desc', 'og_alt', 'tw_title', 'tw_desc',
                'desc_long', 'offer_desc', 'feature_list', 'aria_nav', 'nav_features', 'nav_copybook',
                'nav_ai', 'nav_support', 'download_btn', 'badge', 'h1', 'hero_sub', 'badge_line1',
                'btn_demo', 'device_aria', 'device_pill', 'features_h2', 'features_p', 'c1_title',
                'c1_p', 'c2_title', 'c2_p', 'sheet_title', 'c3_title', 'c3_p', 'c4_title', 'c4_p',
                'privacy_title', 'privacy_sub', 'about_h2', 'about_p', 'fact_platform_dt',
                'fact_pricing_dt', 'fact_lang_dt', 'fact_privacy_dt', 'fact_content_dt', 'fact_ai_dt',
                'footer_brand', 'footer_privacy', 'footer_support', 'footer_licenses']:
        rep(key, tr[key])

    # html lang / canonical / og:url
    s = s.replace(EN['html_lang'], tr['html_lang'])
    s = s.replace(EN['canonical'], f'<link rel="canonical" href="{url}">')
    s = s.replace(EN['og_url'], f'<meta property="og:url" content="{url}">')

    # og:locale + alternates
    old_loc = '''  <meta property="og:locale" content="en_US">
  <meta property="og:locale:alternate" content="zh_CN">
  <meta property="og:locale:alternate" content="zh_TW">
  <meta property="og:locale:alternate" content="ja_JP">
  <meta property="og:locale:alternate" content="ko_KR">'''
    new_loc = f'  <meta property="og:locale" content="{meta["og_locale"]}">'
    for loc in OG_LOCALES:
        if loc != meta['og_locale']:
            new_loc += f'\n  <meta property="og:locale:alternate" content="{loc}">'
    assert old_loc in s, f'{locale}: og locale block'
    s = s.replace(old_loc, new_loc)

    # og / twitter image
    s = s.replace(EN['og_image'], f'<meta property="og:image" content="__SITE_BASE__/assets/{meta["og_image"]}">')
    s = s.replace(EN['tw_image'], f'<meta name="twitter:image" content="__SITE_BASE__/assets/{meta["og_image"]}">')

    # asset paths
    s = s.replace('href="assets/', 'href="../assets/').replace('src="assets/', 'src="../assets/')

    # JSON-LD
    s = s.replace(EN['inlang_website'],
                  '      "inLanguage": [\n        "en",\n        "zh-CN",\n        "zh-Hant",\n        "ja",\n        "ko"\n      ],')
    s = s.replace(EN['app_url'],
                  f'      "url": "{url}",\n      "image": "__SITE_BASE__/assets/icon-1024.png",')

    # language menu
    old_menu_start = s.index('<details class="lang-menu">')
    old_menu_end = s.index('</details>', old_menu_start) + len('</details>')
    s = s[:old_menu_start] + lang_menu('../', meta['code']) + s[old_menu_end:]

    return s


def main():
    template = open(TEMPLATE, encoding='utf-8').read()
    for locale, meta in LOCALES.items():
        out_dir = os.path.join(ROOT, locale)
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, 'index.html')
        html = build(locale, meta, template)
        with open(out_path, 'w', encoding='utf-8') as f:
            f.write(html)
        print('wrote', out_path, len(html), 'chars')


if __name__ == '__main__':
    main()
