"""مولّد تلقائياً — مكتبة khatt لـ APL.

مكتبة khatt للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية khatt، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

KHATT_FUNCS = {
    "خات_ارابيزي_فروم_ارابيزي": "khatt.arabizi.from_arabizi",
    "خات_ارابيزي_هل_ارابيزي": "khatt.arabizi.is_arabizi",
    "خات_ارت_يماج_ارت_إلى_سفج": "khatt.art_image.art_to_svg",
    "خات_ارت_يماج_ارت_إلى_هتمل": "khatt.art_image.art_to_html",
    "خات_ارت_يماج_ارت_إلى_يماج": "khatt.art_image.art_to_image",
    "خات_ارت_يماج_بينت": "khatt.art_image.paint",
    "خات_ارت_يماج_كانفاس_حجم": "khatt.art_image.canvas_size",
    "خات_اريس_بوت_نص": "khatt.arrays.put_text",
    "خات_باليت_افيلابل_باليتيس": "khatt.palette.available_palettes",
    "خات_باليت_باليت_كولورس": "khatt.palette.palette_colors",
    "خات_باليت_سيل_كولورس": "khatt.palette.cell_colors",
    "خات_باليت_كولور_ارت": "khatt.palette.color_art",
    "خات_بيلو_تيكستبوكس": "khatt.pillow.textbbox",
    "خات_بيلو_تيكستلينجث": "khatt.pillow.textlength",
    "خات_بيلو_راوتينج": "khatt.pillow.routing",
    "خات_بيلو_نص": "khatt.pillow.text",
    "خات_تك_تك_يماج": "khatt.tk.tk_image",
    "خات_تيرمينال_اربط_ليتيرس": "khatt.terminal.join_letters",
    "خات_تيرمينال_تيرمينال_شابيس_ارابيك": "khatt.terminal.terminal_shapes_arabic",
    "خات_تيرمينال_فور_تيرمينال": "khatt.terminal.for_terminal",
    "خات_تيرمينال_كيب_ين_سيلس": "khatt.terminal.keep_in_cells",
    "خات_جيوميتري_كلمة_بوكس": "khatt.geometry.WordBox",
    "خات_جيوميتري_كلمة_بوكسيس": "khatt.geometry.word_boxes",
    "خات_دراو_دراو_نص": "khatt.draw.draw_text",
    "خات_دراو_سبان": "khatt.draw.Span",
    "خات_دراو_كلمة_ارت": "khatt.draw.word_art",
    "خات_دراو_نص_بوكس": "khatt.draw.text_bbox",
    "خات_دراو_نص_وفيرفلو_وارنينج": "khatt.draw.TextOverflowWarning",
    "خات_دراو_وفيرلي": "khatt.draw.overlay",
    "خات_ديجيتس_ارابيك_ديجيتس": "khatt.digits.arabic_digits",
    "خات_ديجيتس_ويث_ديجيتس": "khatt.digits.with_digits",
    "خات_راستير_إلى_جريد": "khatt.raster.to_grid",
    "خات_راستير_بلوك": "khatt.raster.Block",
    "خات_راستير_راستيريز": "khatt.raster.rasterize",
    "خات_راستير_كومبوس": "khatt.raster.compose",
    "خات_راستير_كومبوس_أسطر": "khatt.raster.compose_lines",
    "خات_راستير_كومبوس_بلوك": "khatt.raster.compose_block",
    "خات_راستير_ميسور": "khatt.raster.measure",
    "خات_راستير_يستيمات": "khatt.raster.estimate",
    "خات_ريسكوي_ريشابيد_نص_وارنينج": "khatt.rescue.ReshapedTextWarning",
    "خات_ريسكوي_هل_ريشابيد": "khatt.rescue.is_reshaped",
    "خات_ريسكوي_ونريشاب": "khatt.rescue.unreshape",
    "خات_ريسيبت_ريسيبت_يماج": "khatt.receipt.receipt_image",
    "خات_ريندير": "khatt.render",
    "خات_ريندير_يماج": "khatt.render_image",
    "خات_سفج_ريندير_سفج": "khatt.svg.render_svg",
    "خات_شابينج_أساس_ديريكتيون": "khatt.shaping.base_direction",
    "خات_شابينج_ستريب_تاشكيل": "khatt.shaping.strip_tashkeel",
    "خات_شابينج_شاب": "khatt.shaping.shape",
    "خات_شابينج_شابيد_جليف": "khatt.shaping.ShapedGlyph",
    "خات_شابينج_فارياتيونس": "khatt.shaping.variations",
    "خات_شابينج_فيرتيكال_ميتريكس": "khatt.shaping.vertical_metrics",
    "خات_شابينج_ميسينج_تشاراكتيرس": "khatt.shaping.missing_characters",
    "خات_شابينج_ونسوبورتيد_تشاراكتير_وارنينج": "khatt.shaping.UnsupportedCharacterWarning",
    "خات_شابينج_ونيتس_بير_يم": "khatt.shaping.units_per_em",
    "خات_فراميس_افيلابل_فراميس": "khatt.frames.available_frames",
    "خات_فراميس_بوكس_ريكتس": "khatt.frames.box_rects",
    "خات_فراميس_فرام_ارت": "khatt.frames.frame_art",
    "خات_فونتس_افيلابل_فونتس": "khatt.fonts.available_fonts",
    "خات_فونتس_فونت_باثس": "khatt.fonts.font_paths",
    "خات_فونتس_فونت_مسار": "khatt.fonts.font_path",
    "خات_كابتيون_كابتيون_يماج": "khatt.caption.caption_image",
    "خات_كاشيدا_جوستيفي": "khatt.kashida.justify",
    "خات_كاشيدا_جوستيفي_بوينت": "khatt.kashida.justify_point",
    "خات_كاشيدا_ستريتش": "khatt.kashida.stretch",
    "خات_كاشيدا_كاشيدا_بوينتس": "khatt.kashida.kashida_points",
    "خات_كلمات_جمّع_كلمات": "khatt.words.group_words",
    "خات_كلمات_كابتيون_ستيب": "khatt.words.CaptionStep",
    "خات_كلمات_كابتيون_ستيبس": "khatt.words.caption_steps",
    "خات_كلمات_كلمات_فروم_كوران": "khatt.words.words_from_quran",
    "خات_كلمات_كلمات_فروم_وهيسبير": "khatt.words.words_from_whisper",
    "خات_كلمات_كلمة": "khatt.words.Word",
    "خات_كلي_مين": "khatt.cli.main",
    "خات_كورفيس_ارك": "khatt.curves.Arc",
    "خات_كورفيس_افيلابل_كورفيس": "khatt.curves.available_curves",
    "خات_كورفيس_بيند": "khatt.curves.bend",
    "خات_كورفيس_جلب_كورف": "khatt.curves.get_curve",
    "خات_كورفيس_واف": "khatt.curves.Wave",
    "خات_كولور_رجبا": "khatt.color.rgba",
    "خات_لياوت_باراجرافس": "khatt.layout.paragraphs",
    "خات_لياوت_ريندير_جريدس": "khatt.layout.render_grids",
    "خات_لياوت_ريندير_ينك": "khatt.layout.render_ink",
    "خات_لياوت_سطر_بيتش": "khatt.layout.line_pitch",
    "خات_لياوت_سماليست_سباسيد_حجم": "khatt.layout.smallest_spaced_size",
    "خات_لياوت_لارجيست_حجم": "khatt.layout.largest_size",
    "خات_لياوت_لياوت_بلوك": "khatt.layout.layout_block",
    "خات_لياوت_ميسور_بلوك": "khatt.layout.measure_block",
    "خات_لياوت_نص_بلوك": "khatt.layout.TextBlock",
    "خات_لياوت_وراب": "khatt.layout.wrap",
    "خات_لياوت_يستيمات_بلوك": "khatt.layout.estimate_block",
    "خات_مابير_افيلابل_ستيليس": "khatt.mapper.available_styles",
    "خات_مابير_جلب_ستيل": "khatt.mapper.get_style",
    "خات_مابير_ستيل": "khatt.mapper.Style",
    "خات_مابير_طبّق_يماج": "khatt.mapper.map_image",
    "خات_مابير_فيل_تشاراكتيرس": "khatt.mapper.fill_characters",
    "خات_ميسينج_تشاراكتيرس": "khatt.missing_characters",
    "خات_وكر_اكتب_وكر_داتاسيت": "khatt.ocr.write_ocr_dataset",
    "خات_وكر_وكر_أسطر": "khatt.ocr.ocr_lines",
    "خات_وكر_وكر_سطر": "khatt.ocr.OcrLine",
    "خات_وكر_وكر_كلمة": "khatt.ocr.OcrWord",
    "خات_يفيكتس_افيلابل_يفيكتس": "khatt.effects.available_effects",
    "خات_يفيكتس_جرادينت": "khatt.effects.Gradient",
    "خات_يفيكتس_جلب_يفيكت": "khatt.effects.get_effect",
    "خات_يفيكتس_جلو": "khatt.effects.Glow",
    "خات_يفيكتس_شادو": "khatt.effects.Shadow",
    "خات_يفيكتس_كومبوس": "khatt.effects.compose",
    "خات_يفيكتس_مارجين": "khatt.effects.margin",
    "خات_يفيكتس_يفيكت": "khatt.effects.Effect",
    "خات_يفيكتس_يكسترود": "khatt.effects.Extrude",
}

KHATT_CONSTS = {
    "خات_ارت_يماج_CELL_اسبيكت": "khatt.art_image.CELL_ASPECT",
    "خات_افتراضي_SIZE": "khatt.DEFAULT_SIZE",
    "خات_بيلو_فالباك_FONT": "khatt.pillow.FALLBACK_FONT",
    "خات_دراو_WORD_ART_FONT": "khatt.draw.WORD_ART_FONT",
    "خات_دراو_افتراضي_LINE_سباسينج": "khatt.draw.DEFAULT_LINE_SPACING",
    "خات_راستير_CELL_اسبيكت": "khatt.raster.CELL_ASPECT",
    "خات_راستير_ريندير_PPEM": "khatt.raster.RENDER_PPEM",
    "خات_راستير_سوبيكسيل_STEPS": "khatt.raster.SUBPIXEL_STEPS",
    "خات_شابينج_ريجولار_ويغت": "khatt.shaping.REGULAR_WEIGHT",
    "خات_كاشيدا_MOST_كاشيدا": "khatt.kashida.MOST_KASHIDA",
    "خات_كاشيدا_تاتويل": "khatt.kashida.TATWEEL",
    "خات_كلي_WORD_ART_FONT": "khatt.cli.WORD_ART_FONT",
    "خات_كورفيس_MAX_ARC": "khatt.curves.MAX_ARC",
    "خات_لياوت_CELL_اسبيكت": "khatt.layout.CELL_ASPECT",
    "خات_لياوت_IMAGE_LINE_GAP": "khatt.layout.IMAGE_LINE_GAP",
    "خات_لياوت_افتراضي_SIZE": "khatt.layout.DEFAULT_SIZE",
    "خات_لياوت_تاتويل": "khatt.layout.TATWEEL",
    "خات_لياوت_ريندير_PPEM": "khatt.layout.RENDER_PPEM",
    "خات_مابير_افتراضي_FILL": "khatt.mapper.DEFAULT_FILL",
}

IMPORT_MODULES = ['khatt', 'khatt.animate', 'khatt.arabizi', 'khatt.arrays', 'khatt.art_image', 'khatt.calligram', 'khatt.caption', 'khatt.cli', 'khatt.color', 'khatt.curves', 'khatt.digits', 'khatt.doctor', 'khatt.draw', 'khatt.effects', 'khatt.fetch', 'khatt.fonts', 'khatt.frames', 'khatt.geometry', 'khatt.kashida', 'khatt.layout', 'khatt.mapper', 'khatt.ocr', 'khatt.palette', 'khatt.pillow', 'khatt.poem', 'khatt.raster', 'khatt.receipt', 'khatt.rescue', 'khatt.shaping', 'khatt.svg', 'khatt.terminal', 'khatt.tk', 'khatt.words', 'khatt.zakhrafa']
IMPORT_CHECK = r"(?<![\w.])(?:khatt)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

KHATT_HELP = [
    "# khatt - مكتبة khatt للغة APL",
]

_KHATT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _khatt_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in KHATT_CONSTS:
        return KHATT_CONSTS[word]
    if word in KHATT_FUNCS:
        return KHATT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def KHATT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _KHATT_TOKEN.sub(_khatt_replace, text)
