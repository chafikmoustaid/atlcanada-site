#!/bin/sh
# À lancer après build_news.py / build_pages.py / build_pages_ar.py, dans cet ordre.
cd "$(dirname "$0")/.." || exit 1
python3 tools/build_privacy.py
python3 tools/contact_icons.py
python3 tools/icons_v2.py
python3 tools/contact_band.py
python3 tools/cta_circles.py
python3 tools/header_social.py
python3 tools/site_extras.py
python3 tools/calc_promo.py
python3 tools/ccic_link.py
python3 tools/eval_link.py
python3 tools/fees_link.py
python3 tools/fees_box.py
python3 tools/home_fees.py
python3 tools/share_link.py
python3 tools/en_link.py
python3 tools/lang_flags.py
python3 tools/ar_news_link.py
python3 tools/privacy_links.py
python3 tools/no_hours.py
python3 tools/seo_fix.py
python3 tools/lang_switch_fix.py
python3 tools/consultant_name.py
python3 tools/linkedin_links.py
python3 tools/worldwide.py
python3 tools/home_hero.py
python3 tools/price_cta.py
python3 tools/price_faq.py
python3 tools/ar_typo.py
python3 tools/fr_en_typo.py
python3 tools/swap_offices.py
python3 tools/sitemap_dates.py
python3 tools/service_schema.py
python3 tools/build_llms_full.py
python3 tools/css_version.py
python3 tools/og_lang.py
