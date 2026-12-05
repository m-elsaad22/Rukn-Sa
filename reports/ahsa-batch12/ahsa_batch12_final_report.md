# تقرير نهائي — أحساء دفعة 12: مظلات/سواتر + حدائق/مسابح (RSCA-20)

**الموقع:** https://www.rukn-eltatawer.com/sa/  
**تاريخ التنفيذ:** 2026-12-05  
**حالة المحتوى الجديد:** مسودات فقط  
**هاتف:** `+966552481093` / SEO `0552481093`  
**لم يُغيَّر:** منشورات سابقة؛ لا حذف/إعادة توجيه؛ لا إعدادات إضافات عامة؛ لا نشر.

## ملخص

| البند | العدد |
|--------|------:|
| رُوجعت | **20** |
| مسودات أُنشئت | **19** (24309–24327) |
| مستبعدة | **1** (عزل مسابح — دفعة 2 / `24175`) |

**كلمات عربية للمسودات الجديدة:** أدنى **1640** — أقصى **1737** (الكل ≥1500).

### هيكل H2 (دفعة 12)

الفراغ والغرض → النظام → التركيب → صيانة موسمية → FAQ خارجي

### المسودات الجديدة

| slug | كلمات |
|------|------:|
| awnings-installation-ahsa | 1737 |
| fences-screens-ahsa | 1696 |
| pergola-installation-ahsa | 1670 |
| wooden-arbor-ahsa | 1695 |
| hangar-installation-ahsa | 1655 |
| block-fences-ahsa | 1690 |
| landscaping-ahsa | 1646 |
| artificial-grass-ahsa | 1671 |
| grass-wall-ahsa | 1679 |
| garden-seating-ahsa | 1707 |
| artificial-waterfall-ahsa | 1705 |
| wall-fountain-ahsa | 1693 |
| natural-grass-cutting-ahsa | 1712 |
| garden-cleaning-ahsa | 1640 |
| roof-garden-ahsa | 1698 |
| pool-cleaning-ahsa | 1699 |
| pool-maintenance-ahsa | 1659 |
| pool-pumps-ahsa | 1651 |
| pool-filters-ahsa | 1672 |

### مستبعد بنفس النية

- **عزل مسابح** → `pool-waterproofing-ahsa` (ID **24175**, draft من دفعة العزل) — لا نسخة ثانية.

### الخدمات المُنشأة

تركيب مظلات؛ تركيب سواتر؛ تركيب برجولات؛ تركيب عرائش خشبية؛ تركيب هنجر؛ بناء أسوار طابوق؛ تنسيق حدائق؛ تركيب عشب صناعي؛ تركيب عشب جداري؛ إنشاء جلسات حدائق؛ تركيب شلالات اصطناعية؛ تركيب نوافير جدارية؛ قص عشب طبيعي؛ تنظيف حدائق؛ تصميم حدائق أسطح؛ تنظيف مسابح؛ صيانة مسابح؛ مضخات المسابح؛ فلاتر المسابح.

## بوابة الجودة

1. عنوان = خدمة واحدة (مظلات منفصلة عن سواتر؛ مضخات منفصلة عن فلاتر).
2. هيكل خارجي مختلف عن دفعات سابقة.
3. مقدمات وFAQ غير منسوخة؛ بدون فقرة واحة موحّدة؛ بدون أسعار مختلقة.
4. روابط داخلية لصفحات موجودة؛ مقالات المسابح تشير لمسودة العزل دون دمج العنوان.

## ملفات التسليم

- `/cursor/stores/bc-64c23f33-0042-4da8-b945-442fb8d0b9d8/docs/ahsa_batch12_audit.csv`
- `/cursor/stores/bc-64c23f33-0042-4da8-b945-442fb8d0b9d8/docs/ahsa_batch12_creation_report.csv`
- `/cursor/stores/bc-64c23f33-0042-4da8-b945-442fb8d0b9d8/docs/ahsa_batch12_final_report.md`
- مرآة: `reports/ahsa-batch12/`

## سكربتات

`scripts/ahsa_batch12_{targets,content,rich_bodies,generate_bodies,wp,run_audit,create_drafts}.py`
