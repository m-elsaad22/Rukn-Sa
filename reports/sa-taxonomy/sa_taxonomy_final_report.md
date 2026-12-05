# SA Taxonomy Linking — Final Report (RSCA-9)

**Site:** https://www.rukn-eltatawer.com/sa/
**Date:** 2026-12-05 01:30 UTC
**Scope:** published posts + drafts; taxonomies only (no body/title/slug/SEO edits).
**Branch:** `cursor/sa-taxonomy-linking-9496`

## Counts

| Metric | Count |
|--------|------:|
| Scanned | 1867 |
| Published | 1727 |
| Drafts | 140 |
| Posts updated (this resume apply) | 55 |
| Remaining need_update | 0 |
| Terms created (campaign total) | 54 |
| Unclear (city and/or service) | 9 |
| Update errors | 0 |

## Resume outcome

- Prior worker planned ~1786 updates and created **54 terms** (44 cities + 10 category leaves), then stalled mid-apply.
- Re-inventory found most planned links already present live; **52** posts still missing additive links.
- This resume applied **55** taxonomy writes (4 workers, paced) with **0** HTTP errors.
- Final replan: **need_update=0**. Only **9** national guide posts stay without a city (intentional).
- Ahsa batch1 drafts **24095–24101** are linked to الأحساء + leak/insulation categories.
- English `en-*` posts already use Polylang `-en` city/category terms; WP silently drops Arabic term IDs on those posts — treated as linked via same-name language variants.

## Rules applied

- Additive taxonomy assignment; existing correct terms kept.
- Prefer existing city/category terms by Arabic name / slug; create only when missing.
- No city-service combo categories (pattern not present on site).
- Primary city when clear; neighborhood variants mapped to parent city.
- الهفوف / المبرز mapped to الأحساء.
- Duplicate الرياض: Arabic posts prefer high-count term; English posts keep `-en` city term.
- Article bodies, titles, slugs, and SEO meta untouched.

## Created terms

| Term | Taxonomy | Parent | Slug | ID |
|------|----------|-------:|------|---:|
| تنظيف سجاد وموكيت | category | 251 | carpet-cleaning | 3665 |
| تنظيف مسابح | category | 2364 | pool-cleaning | 3669 |
| تنظيف مكاتب | category | 251 | office-cleaning | 3663 |
| جلي وتلميع رخام | category | 251 | marble-polishing | 3671 |
| غسيل وتنظيف المكيفات | category | 2590 | ac-cleaning-washing | 3667 |
| كهربائي منازل | category | 2590 | home-electrician | 3673 |
| مكافحة البعوض والذباب | category | 83 | mosquito-fly-control | 3679 |
| مكافحة الثعابين | category | 83 | snake-control | 3681 |
| مكافحة النمل | category | 83 | ant-control | 3677 |
| نقل عفش وتغليف | category | 2775 | furniture-moving-packaging | 3675 |
| أبو عريش | cities | 0 | abu-arish | 3735 |
| أملج | cities | 0 | umluj | 3685 |
| الأفلاج | cities | 0 | al-aflaj | 3745 |
| البكيرية | cities | 0 | al-bukayriyah | 3697 |
| الجموم | cities | 0 | al-jumum | 3717 |
| الحناكية | cities | 0 | al-hinakiyah | 3709 |
| الخرج | cities | 0 | al-kharj | 3755 |
| الرس | cities | 0 | ar-rass | 3699 |
| الزلفي | cities | 0 | al-zulfi | 3753 |
| الظهران | cities | 0 | dhahran | 3769 |
| العلا | cities | 0 | alula | 3713 |
| القريات | cities | 0 | al-qurayyat | 3729 |
| القنفذة | cities | 0 | al-qunfudhah | 3761 |
| الليث | cities | 0 | al-lith | 3759 |
| المجمعة | cities | 0 | al-majmaah | 3749 |
| المخواة | cities | 0 | al-makhwah | 3701 |
| المندق | cities | 0 | al-mandaq | 3687 |
| المهد | cities | 0 | al-mahd | 3711 |
| النعيرية | cities | 0 | an-nuayriyah | 3691 |
| النماص | cities | 0 | al-namas | 3695 |
| الوجه | cities | 0 | al-wajh | 3725 |
| بدر | cities | 0 | badr | 3715 |
| بلجرشي | cities | 0 | baljurashi | 3703 |
| بيشة | cities | 0 | bisha | 3743 |
| تثليث | cities | 0 | tathlith | 3707 |
| تنومة | cities | 0 | tanuma | 3693 |
| حفر الباطن | cities | 0 | hafar-al-batin | 3721 |
| دومة الجندل | cities | 0 | dumat-al-jandal | 3727 |
| رأس تنورة | cities | 0 | ras-tanura | 3757 |
| رابغ | cities | 0 | rabigh | 3719 |
| رفحاء | cities | 0 | rafha | 3733 |
| سراة عبيدة | cities | 0 | sarat-obaidah | 3739 |
| سكاكا | cities | 0 | sakakah | 3765 |
| شرورة | cities | 0 | sharurah | 3683 |
| شقراء | cities | 0 | shaqra | 3751 |
| صامطة | cities | 0 | samtah | 3689 |
| صبيا | cities | 0 | sabya | 3737 |
| ضباء | cities | 0 | duba | 3723 |
| طريف | cities | 0 | turaif | 3731 |
| ظهران الجنوب | cities | 0 | zahran-al-janoub | 3705 |
| عرعر | cities | 0 | arar | 3763 |
| عنيزة | cities | 0 | unaizah | 3767 |
| محايل عسير | cities | 0 | muhayil-asir | 3741 |
| وادي الدواسر | cities | 0 | wadi-ad-dawasir | 3747 |

## Unclear / human review (national guides — no city)

- `10422` `ahmyh-alsyanh-aldwryh` — unclear-city-national
- `10421` `mta-thtaj-lfhs-altsrbat` — unclear-city-national
- `10420` `nsayh-llanayh-balmnzl` — unclear-city-national
- `10409` `sbakh-wsyanh-aamh` — unclear-city-national
- `10408` `mkafhh-alhshrat` — unclear-city-national
- `10407` `tnzyf-wtaqym` — unclear-city-national
- `10406` `syanh-altkyyf` — unclear-city-national
- `10405` `azl-alasth` — unclear-city-national
- `10404` `kshf-tsrbat-almyah` — unclear-city-national

## Deliverables

- `sa_taxonomy_audit_before.csv`
- `sa_taxonomy_changes.csv`
- `sa_taxonomy_created_terms.csv`
- `sa_taxonomy_final_report.md`
- Scripts under `scripts/sa_taxonomy_*.py`
