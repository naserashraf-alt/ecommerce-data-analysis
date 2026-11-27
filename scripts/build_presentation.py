import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE

def create_deck():
    prs = Presentation()
    # 16:9 widescreen
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    # Color Palette Constants
    BG_DARK = RGBColor(15, 23, 42)       # Slate 900
    BG_CARD_DARK = RGBColor(30, 41, 59)  # Slate 800
    BG_LIGHT = RGBColor(248, 250, 252)   # Slate 50
    CARD_WHITE = RGBColor(255, 255, 255)
    CARD_BORDER = RGBColor(226, 232, 240)
    PRIMARY_BLUE = RGBColor(37, 99, 235) # Blue 600
    ACCENT_CYAN = RGBColor(6, 182, 212)  # Cyan 500
    TEXT_DARK = RGBColor(15, 23, 42)
    TEXT_MUTED = RGBColor(100, 116, 139) # Slate 500
    TEXT_WHITE = RGBColor(255, 255, 255)
    ACCENT_GREEN = RGBColor(16, 185, 129)
    ACCENT_ORANGE = RGBColor(245, 158, 11)
    CODE_BG = RGBColor(241, 245, 249)

    img_dir = r'C:\Users\ELSAKR TECH\.gemini\antigravity\scratch\ecommerce_data_analysis\output\visualizations'

    def add_header(slide, title_text, category_text=None, is_dark=False):
        # Header background banner
        header_shape = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(1.15)
        )
        header_shape.fill.solid()
        header_shape.fill.fore_color.rgb = BG_DARK if not is_dark else BG_CARD_DARK
        header_shape.line.color.rgb = BG_DARK

        # Category / Breadcrumb
        if category_text:
            cat_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.12), Inches(11.5), Inches(0.3))
            tf_c = cat_box.text_frame
            tf_c.word_wrap = True
            tf_c.margin_left = tf_c.margin_top = tf_c.margin_right = tf_c.margin_bottom = 0
            p_c = tf_c.paragraphs[0]
            p_c.text = category_text.upper()
            p_c.font.size = Pt(10)
            p_c.font.bold = True
            p_c.font.color.rgb = ACCENT_CYAN

        # Title
        title_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.42), Inches(11.5), Inches(0.6))
        tf = title_box.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
        p = tf.paragraphs[0]
        p.text = title_text
        p.font.size = Pt(22)
        p.font.bold = True
        p.font.color.rgb = TEXT_WHITE

    def add_card(slide, left, top, width, height, bg_color=CARD_WHITE, border_color=CARD_BORDER):
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
        card.fill.solid()
        card.fill.fore_color.rgb = bg_color
        if border_color:
            card.line.color.rgb = border_color
            card.line.width = Pt(1)
        else:
            card.line.fill.background()
        return card

    # ==========================================
    # SLIDE 1: Title Slide (Dark Theme)
    # ==========================================
    s1 = prs.slides.add_slide(blank_layout)
    bg1 = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
    bg1.fill.solid()
    bg1.fill.fore_color.rgb = BG_DARK
    bg1.line.fill.background()

    # Title Card
    tbox = s1.shapes.add_textbox(Inches(1.0), Inches(1.8), Inches(11.333), Inches(4.0))
    tf1 = tbox.text_frame
    tf1.word_wrap = True

    p0 = tf1.paragraphs[0]
    p0.text = "E-COMMERCE DATA ANALYSIS & QUALITY OPTIMIZATION"
    p0.font.size = Pt(13)
    p0.font.bold = True
    p0.font.color.rgb = ACCENT_CYAN
    p0.space_after = Pt(14)

    p1 = tf1.add_paragraph()
    p1.text = "Comprehensive Exploratory Analysis,\nData Quality Imputation & Multi-Library Visualizations"
    p1.font.size = Pt(32)
    p1.font.bold = True
    p1.font.color.rgb = TEXT_WHITE
    p1.space_after = Pt(20)

    p2 = tf1.add_paragraph()
    p2.text = "Python (Pandas, Seaborn, Plotly) | 5,000,000 Transactions | Egyptian Retail Market (2022-2025)"
    p2.font.size = Pt(14)
    p2.font.color.rgb = RGBColor(148, 163, 184)
    p2.space_after = Pt(28)

    # Badges / Metrics at bottom
    badges = [
        ("5,000,000", "Total Transactions"),
        ("88.05 B EGP", "Gross Sales Revenue"),
        ("250,000", "Duplicates Cleaned"),
        ("0 Nulls", "100% Quality Verified")
    ]
    for i, (b_val, b_lbl) in enumerate(badges):
        b_left = Inches(1.0 + i * 2.85)
        add_card(s1, b_left, Inches(5.6), Inches(2.7), Inches(1.2), bg_color=BG_CARD_DARK, border_color=PRIMARY_BLUE)
        tb = s1.shapes.add_textbox(b_left + Inches(0.15), Inches(5.7), Inches(2.4), Inches(1.0))
        tf_b = tb.text_frame
        tf_b.word_wrap = True
        pb1 = tf_b.paragraphs[0]
        pb1.text = b_val
        pb1.font.size = Pt(20)
        pb1.font.bold = True
        pb1.font.color.rgb = TEXT_WHITE
        pb2 = tf_b.add_paragraph()
        pb2.text = b_lbl
        pb2.font.size = Pt(11)
        pb2.font.color.rgb = ACCENT_CYAN

    # ==========================================
    # SLIDE 2: Project Introduction & Executive Objectives
    # ==========================================
    s2 = prs.slides.add_slide(blank_layout)
    add_header(s2, "Project Introduction & Strategic Objectives", "Overview & Scope")
    
    # 3 Strategic pillars cards
    pillars = [
        ("1. Data Integrity & Auditing", "Identify and resolve structural anomalies, missingness, and duplication across 5M raw records without synthetic distortion.", PRIMARY_BLUE),
        ("2. Mathematical Reconstruction", "Exploit underlying commercial domain rules (Price × Qty × Discount = Total) to reconstruct corrupted financial data with 100% accuracy.", ACCENT_GREEN),
        ("3. Multi-Library Analytics", "Deliver actionable commercial intelligence using Pandas for aggregations, Seaborn for statistical modeling, and Plotly for interactive dashboards.", ACCENT_ORANGE)
    ]
    for i, (p_title, p_desc, p_color) in enumerate(pillars):
        c_left = Inches(0.8 + i * 3.95)
        add_card(s2, c_left, Inches(1.5), Inches(3.8), Inches(2.2))
        # Top color accent bar
        bar = s2.shapes.add_shape(MSO_SHAPE.RECTANGLE, c_left, Inches(1.5), Inches(3.8), Inches(0.1))
        bar.fill.solid()
        bar.fill.fore_color.rgb = p_color
        bar.line.fill.background()

        tb = s2.shapes.add_textbox(c_left + Inches(0.2), Inches(1.75), Inches(3.4), Inches(1.8))
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = p_title
        p.font.size = Pt(15)
        p.font.bold = True
        p.font.color.rgb = TEXT_DARK
        p.space_after = Pt(8)
        p_sub = tf.add_paragraph()
        p_sub.text = p_desc
        p_sub.font.size = Pt(12)
        p_sub.font.color.rgb = TEXT_MUTED

    # Bottom Scope Summary Card
    add_card(s2, Inches(0.8), Inches(4.0), Inches(11.733), Inches(2.9))
    tb_scope = s2.shapes.add_textbox(Inches(1.1), Inches(4.2), Inches(11.1), Inches(2.5))
    tf_s = tb_scope.text_frame
    tf_s.word_wrap = True
    ps = tf_s.paragraphs[0]
    ps.text = "Commercial Scope & Market Landscape"
    ps.font.size = Pt(16)
    ps.font.bold = True
    ps.font.color.rgb = PRIMARY_BLUE
    ps.space_after = Pt(10)

    scope_points = [
        "• Market Coverage: 10 major Egyptian governorates (Cairo, Giza, Alexandria, Tanta, Mansoura, Suez, Ismailia, Port Said, Aswan, Luxor).",
        "• Category Diversity: 7 core retail verticals (Electronics, Home & Kitchen, Clothing, Beauty, Sports, Books, Toys) covering 35 unique SKUs.",
        "• Omnichannel Fulfillment: Full lifecycle tracking from Processing and Shipped to Delivered, Returned, and Cancelled.",
        "• Payment Inclusivity: Comprehensive payment tracking spanning Credit Cards, Debit Cards, Digital Wallets, Cash on Delivery, and Bank Transfers."
    ]
    for pt in scope_points:
        p_pt = tf_s.add_paragraph()
        p_pt.text = pt
        p_pt.font.size = Pt(12.5)
        p_pt.font.color.rgb = TEXT_DARK
        p_pt.space_after = Pt(6)

    # ==========================================
    # SLIDE 3: Dataset Architecture & Schema Understanding
    # ==========================================
    s3 = prs.slides.add_slide(blank_layout)
    add_header(s3, "Dataset Architecture & Feature Engineering Schema", "Data Understanding")

    # Table of columns
    add_card(s3, Inches(0.8), Inches(1.4), Inches(11.733), Inches(5.6))
    schema_box = s3.shapes.add_textbox(Inches(1.0), Inches(1.5), Inches(11.3), Inches(5.3))
    tfs = schema_box.text_frame
    tfs.word_wrap = True

    p = tfs.paragraphs[0]
    p.text = "Feature Matrix Breakdown (14 Attributes across 5 Functional Domains)"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = PRIMARY_BLUE
    p.space_after = Pt(12)

    schema_rows = [
        ("1. Identifiers", "transaction_id (int64), customer_id (float64 -> int64)", "Unique system transaction key and registered buyer identifier."),
        ("2. Temporal", "transaction_date (object -> datetime64[ns])", "Transaction timestamp spanning 1,461 calendar days (Jan 2022 - Dec 2025)."),
        ("3. Product Dimensions", "product_category (str), product_name (str)", "7 primary retail categories and 35 distinct catalog SKUs."),
        ("4. Financial Metrics", "quantity, unit_price, discount_rate, total_amount", "Commercial values governed by: total_amount = qty * unit_price * (1 - discount)."),
        ("5. Customer Profile", "customer_age (float64 -> int32), city (str)", "Buyer age (18 - 70 years) and geographic shipping location across 10 governorates."),
        ("6. Operations & Logistics", "payment_method (str), order_status (str), delivery_days (int32)", "Fulfillment cycle time, payment instrument, and delivery final status.")
    ]
    for domain, cols, desc in schema_rows:
        pd_p = tfs.add_paragraph()
        pd_p.text = f"• {domain}: {cols}"
        pd_p.font.bold = True
        pd_p.font.size = Pt(12.5)
        pd_p.font.color.rgb = TEXT_DARK
        pd_desc = tfs.add_paragraph()
        pd_desc.text = f"   {desc}"
        pd_desc.font.size = Pt(11.5)
        pd_desc.font.color.rgb = TEXT_MUTED
        pd_desc.space_after = Pt(4)

    # ==========================================
    # SLIDE 4: Missing Values Analysis & Audit
    # ==========================================
    s4 = prs.slides.add_slide(blank_layout)
    add_header(s4, "Data Quality Audit: Missing Values Assessment", "Data Cleaning - Part A")

    # Left Card: Summary Stats
    add_card(s4, Inches(0.8), Inches(1.4), Inches(5.6), Inches(5.6))
    tb_m = s4.shapes.add_textbox(Inches(1.0), Inches(1.55), Inches(5.2), Inches(5.2))
    tf_m = tb_m.text_frame
    tf_m.word_wrap = True

    p = tf_m.paragraphs[0]
    p.text = "Missing Values Distribution by Feature"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = PRIMARY_BLUE
    p.space_after = Pt(10)

    missing_items = [
        ("customer_age", "398,877", "7.98%"),
        ("delivery_days", "299,518", "5.99%"),
        ("city", "249,874", "5.00%"),
        ("payment_method", "200,592", "4.01%"),
        ("discount_rate", "150,354", "3.01%"),
        ("total_amount", "124,917", "2.50%"),
        ("unit_price", "124,527", "2.49%"),
        ("customer_id", "100,427", "2.01%"),
        ("order_status", "100,186", "2.00%"),
        ("quantity", "99,921", "2.00%"),
        ("transaction_date", "75,688", "1.51%"),
        ("product_name", "74,705", "1.49%"),
        ("product_category", "50,116", "1.00%")
    ]
    for col, count, pct in missing_items[:10]:
        pm = tf_m.add_paragraph()
        pm.text = f"• {col.ljust(18)}: {count.rjust(8)} ({pct})"
        pm.font.name = "Consolas"
        pm.font.size = Pt(11)
        pm.font.color.rgb = TEXT_DARK
        pm.space_after = Pt(2)

    # Right Card: Strategic Imputation Philosophy
    add_card(s4, Inches(6.8), Inches(1.4), Inches(5.733), Inches(5.6))
    tb_strat = s4.shapes.add_textbox(Inches(7.0), Inches(1.55), Inches(5.3), Inches(5.2))
    tf_s = tb_strat.text_frame
    tf_s.word_wrap = True

    p = tf_s.paragraphs[0]
    p.text = "Strategic Imputation Philosophy"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = ACCENT_GREEN
    p.space_after = Pt(10)

    strat_points = [
        ("❌ Why NOT Listwise Deletion?", "Dropping any row with a missing cell would discard over 25% of the entire dataset (1.25M+ rows), introducing severe survivor bias and distorting gross revenue."),
        ("📐 Deterministic Business Equations", "Financial variables are mathematically linked. We restore over 92% of missing prices and totals using exact mathematical formulas rather than generic averages."),
        ("🔍 Catalog Lookup Imputation", "Every product name is uniquely bound to one category (Laptop -> Electronics). We recover 46,945 category labels with 100% accuracy."),
        ("📊 Distribution-Preserving Statistics", "Median age (44.0) and median delivery days by city preserve empirical central tendencies without being swayed by boundary conditions.")
    ]
    for st_title, st_desc in strat_points:
        p_t = tf_s.add_paragraph()
        p_t.text = st_title
        p_t.font.bold = True
        p_t.font.size = Pt(12.5)
        p_t.font.color.rgb = TEXT_DARK
        p_d = tf_s.add_paragraph()
        p_d.text = st_desc
        p_d.font.size = Pt(11.5)
        p_d.font.color.rgb = TEXT_MUTED
        p_d.space_after = Pt(8)

    # ==========================================
    # SLIDE 5: Duplicate Values Analysis & Removal
    # ==========================================
    s5 = prs.slides.add_slide(blank_layout)
    add_header(s5, "Duplicate Records Auditing & Deduplication", "Data Cleaning - Part B")

    # 2 Cards: Left stats, Right Code & Action
    add_card(s5, Inches(0.8), Inches(1.4), Inches(5.6), Inches(5.6))
    tb_d = s5.shapes.add_textbox(Inches(1.0), Inches(1.6), Inches(5.2), Inches(5.1))
    tf_d = tb_d.text_frame
    tf_d.word_wrap = True

    p = tf_d.paragraphs[0]
    p.text = "Duplicate Records Identification"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = PRIMARY_BLUE
    p.space_after = Pt(14)

    dup_stats = [
        ("Raw Transaction Records", "5,000,000 rows"),
        ("Identified Duplicate Rows", "250,000 rows (5.00%)"),
        ("Unique Records Post-Deduplication", "4,750,000 rows (95.00%)"),
        ("Post-Deduplication Verified Nulls", "0 remaining duplicates"),
        ("Impact on Gross Revenue", "Prevents ~4.4 Billion EGP in phantom sales inflation")
    ]
    for label, val in dup_stats:
        p_l = tf_d.add_paragraph()
        p_l.text = f"{label}:"
        p_l.font.bold = True
        p_l.font.size = Pt(12)
        p_l.font.color.rgb = TEXT_DARK
        p_v = tf_d.add_paragraph()
        p_v.text = f"  ➜ {val}"
        p_v.font.size = Pt(12.5)
        p_v.font.color.rgb = PRIMARY_BLUE if "Post" in label or "Unique" in label else ACCENT_ORANGE
        p_v.space_after = Pt(8)

    # Right Card: Code Callout
    add_card(s5, Inches(6.8), Inches(1.4), Inches(5.733), Inches(5.6))
    tb_c = s5.shapes.add_textbox(Inches(7.0), Inches(1.6), Inches(5.3), Inches(5.1))
    tf_c = tb_c.text_frame
    tf_c.word_wrap = True

    p = tf_c.paragraphs[0]
    p.text = "Code Implementation & Verification"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = ACCENT_GREEN
    p.space_after = Pt(12)

    code_snippet = (
        "# 1. Calculate Duplicates\n"
        "dup_count = df.duplicated().sum()\n"
        "print(f'Duplicates: {dup_count:,} ({dup_count/len(df):.1%})')\n\n"
        "# 2. Remove Duplicates in-place\n"
        "df.drop_duplicates(inplace=True)\n\n"
        "# 3. Rigorous Verification\n"
        "remaining_dups = df.duplicated().sum()\n"
        "assert remaining_dups == 0, 'Error: Duplicates persist!'\n"
        "print('Verification successful: 0 duplicates!')"
    )
    p_code = tf_c.add_paragraph()
    p_code.text = code_snippet
    p_code.font.name = "Consolas"
    p_code.font.size = Pt(11)
    p_code.font.color.rgb = RGBColor(30, 41, 59)
    p_code.space_after = Pt(16)

    p_note = tf_c.add_paragraph()
    p_note.text = "📌 Key Takeaway:\nExact duplicated rows occur during network retries or batch logging. Removing 250,000 duplicated transactions restores pristine ledger integrity."
    p_note.font.size = Pt(11.5)
    p_note.font.color.rgb = TEXT_MUTED

    # ==========================================
    # SLIDE 6: Advanced Data Cleaning: Mathematical Reconstruction
    # ==========================================
    s6 = prs.slides.add_slide(blank_layout)
    add_header(s6, "Data Cleaning: Mathematical Financial Reconstruction", "Data Cleaning - Part C")

    add_card(s6, Inches(0.8), Inches(1.4), Inches(11.733), Inches(5.6))
    tb_rec = s6.shapes.add_textbox(Inches(1.1), Inches(1.6), Inches(11.1), Inches(5.2))
    tf_r = tb_rec.text_frame
    tf_r.word_wrap = True

    p = tf_r.paragraphs[0]
    p.text = "The Financial Integrity Formula: Total Amount = Quantity × Unit Price × (1 - Discount Rate)"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = PRIMARY_BLUE
    p.space_after = Pt(10)

    eq_desc = [
        ("Case 1: Total Amount Missing", "total_amount = round(quantity * unit_price * (1 - discount_rate), 2)", "Over 116,000 total amounts restored with exact cent precision."),
        ("Case 2: Unit Price Missing", "unit_price = round(total_amount / (quantity * (1 - discount_rate)), 2)", "Over 115,000 unit prices recovered without distorting SKU margins."),
        ("Case 3: Discount Rate Missing", "discount_rate = round(1 - (total_amount / (quantity * unit_price)), 2)", "Over 140,000 discount brackets perfectly resolved."),
        ("Case 4: Quantity Missing", "quantity = round(total_amount / (unit_price * (1 - discount_rate)))", "Over 92,000 order item quantities restored to discrete integers.")
    ]
    for case, formula, res in eq_desc:
        pc = tf_r.add_paragraph()
        pc.text = f"• {case}:"
        pc.font.bold = True
        pc.font.size = Pt(12)
        pc.font.color.rgb = TEXT_DARK
        pf = tf_r.add_paragraph()
        pf.text = f"   Code:  df.loc[mask, target] = {formula}"
        pf.font.name = "Consolas"
        pf.font.size = Pt(11)
        pf.font.color.rgb = PRIMARY_BLUE
        pr = tf_r.add_paragraph()
        pr.text = f"   Result: {res}"
        pr.font.size = Pt(11)
        pr.font.color.rgb = TEXT_MUTED
        pr.space_after = Pt(4)

    # ==========================================
    # SLIDE 7: Before vs. After Cleaning Comparison Matrix
    # ==========================================
    s7 = prs.slides.add_slide(blank_layout)
    add_header(s7, "Before vs. After Cleaning: Transformation Matrix", "Data Cleaning - Part D")

    # Table layout
    rows, cols = 8, 4
    left, top, width, height = Inches(0.8), Inches(1.5), Inches(11.733), Inches(5.3)
    table_shape = s7.shapes.add_table(rows, cols, left, top, width, height)
    table = table_shape.table

    table.columns[0].width = Inches(3.2)
    table.columns[1].width = Inches(2.7)
    table.columns[2].width = Inches(2.7)
    table.columns[3].width = Inches(3.133)

    headers = ["Audit Metric", "Before Cleaning", "After Cleaning", "Business Impact"]
    for i, h in enumerate(headers):
        cell = table.cell(0, i)
        cell.text = h
        cell.fill.solid()
        cell.fill.fore_color.rgb = BG_DARK
        for p in cell.text_frame.paragraphs:
            p.font.bold = True
            p.font.size = Pt(12)
            p.font.color.rgb = TEXT_WHITE
            p.alignment = PP_ALIGN.CENTER

    matrix_data = [
        ("Total Records (Rows)", "5,000,000", "4,677,997", "Removed 250K duplicates & 72K null dates"),
        ("Duplicate Records", "250,000 (5.00%)", "0 (0.00%)", "Eliminated false revenue inflation"),
        ("Missing Values (Total Cells)", "1,848,401 (2.64%)", "0 (0.00%)", "100% complete dataset across all 14 columns"),
        ("Product Category Nulls", "50,116 missing", "0 missing", "46,945 recovered via SKU name mapping"),
        ("Financial Data Integrity", "499,719 corrupted cells", "0 corrupted cells", "92%+ reconstructed via exact formula"),
        ("Date Format", "Unparsed object string", "datetime64[ns]", "Enables time-series & seasonal analysis"),
        ("Memory Footprint", "775.85 MB", "535.34 MB", "31% memory reduction via type casting")
    ]
    for row_idx, row_data in enumerate(matrix_data, start=1):
        for col_idx, text in enumerate(row_data):
            cell = table.cell(row_idx, col_idx)
            cell.text = text
            cell.fill.solid()
            cell.fill.fore_color.rgb = CARD_WHITE if row_idx % 2 == 1 else RGBColor(241, 245, 249)
            for p in cell.text_frame.paragraphs:
                p.font.size = Pt(10.5)
                p.font.color.rgb = TEXT_DARK
                if col_idx in [1, 2]:
                    p.alignment = PP_ALIGN.CENTER
                if col_idx == 2:
                    p.font.bold = True
                    p.font.color.rgb = PRIMARY_BLUE

    # ==========================================
    # SLIDE 8: GroupBy Analysis I: Revenue Dominance by Product Category
    # ==========================================
    s8 = prs.slides.add_slide(blank_layout)
    add_header(s8, "GroupBy Intelligence: Product Category Revenue & Margins", "GroupBy Analysis - Q1 & Q7")

    # Left Card: Summary Stats Table
    add_card(s8, Inches(0.8), Inches(1.4), Inches(6.5), Inches(5.6))
    tb_g1 = s8.shapes.add_textbox(Inches(1.0), Inches(1.55), Inches(6.1), Inches(5.2))
    tf_g1 = tb_g1.text_frame
    tf_g1.word_wrap = True

    p = tf_g1.paragraphs[0]
    p.text = "Commercial Performance Ranking by Product Category"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = PRIMARY_BLUE
    p.space_after = Pt(10)

    cats = [
        ("Electronics", "59,252.56 M", "67.30%", "63,464.92 EGP"),
        ("Home & Kitchen", "14,370.98 M", "16.32%", "17,038.63 EGP"),
        ("Sports", "5,295.98 M", "6.02%", "11,338.82 EGP"),
        ("Clothing", "3,751.61 M", "4.26%", "3,647.90 EGP"),
        ("Beauty", "2,405.80 M", "2.73%", "4,274.70 EGP"),
        ("Toys", "2,141.64 M", "2.43%", "5,716.70 EGP"),
        ("Books", "813.05 M", "0.92%", "1,740.01 EGP")
    ]
    for c_name, c_rev, c_share, c_aov in cats:
        pc = tf_g1.add_paragraph()
        pc.text = f"• {c_name.ljust(15)}: {c_rev.rjust(12)} EGP ({c_share}) | AOV: {c_aov}"
        pc.font.name = "Consolas"
        pc.font.size = Pt(10.5)
        pc.font.color.rgb = TEXT_DARK
        pc.space_after = Pt(3)

    # Right Card: Insights
    add_card(s8, Inches(7.6), Inches(1.4), Inches(4.933), Inches(5.6))
    tb_gi = s8.shapes.add_textbox(Inches(7.8), Inches(1.55), Inches(4.5), Inches(5.2))
    tf_gi = tb_gi.text_frame
    tf_gi.word_wrap = True

    p = tf_gi.paragraphs[0]
    p.text = "Key Category Takeaways"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = ACCENT_GREEN
    p.space_after = Pt(10)

    cat_insights = [
        ("🏆 Uncontested Revenue King", "Electronics alone commands 67.3% of platform revenue (59.25 Billion EGP), driven by high-ticket items (Laptops, Smartphones, Smartwatches)."),
        ("📈 Massive Order Value Disparity", "Electronics AOV (63,465 EGP) is nearly 4x that of Home & Kitchen (17,039 EGP) and 17x that of Clothing (3,648 EGP)."),
        ("📦 The Volume vs. Value Paradox", "Clothing generates the most individual customer orders (1,028,432 orders) and units, but ranks 4th in revenue due to lower average unit price."),
        ("📚 Niche Books & Toys Segments", "Books and Toys generate steady volume but minimal revenue share (< 3.5% combined).")
    ]
    for ci_t, ci_d in cat_insights:
        p_t = tf_gi.add_paragraph()
        p_t.text = ci_t
        p_t.font.bold = True
        p_t.font.size = Pt(12)
        p_t.font.color.rgb = TEXT_DARK
        p_d = tf_gi.add_paragraph()
        p_d.text = ci_d
        p_d.font.size = Pt(11)
        p_d.font.color.rgb = TEXT_MUTED
        p_d.space_after = Pt(6)

    # ==========================================
    # SLIDE 9: GroupBy Analysis II: Geographic Sales Distribution
    # ==========================================
    s9 = prs.slides.add_slide(blank_layout)
    add_header(s9, "GroupBy Intelligence: Geographic Sales across Egyptian Cities", "GroupBy Analysis - Q2 & Q5")

    add_card(s9, Inches(0.8), Inches(1.4), Inches(6.5), Inches(5.6))
    tb_g2 = s9.shapes.add_textbox(Inches(1.0), Inches(1.55), Inches(6.1), Inches(5.2))
    tf_g2 = tb_g2.text_frame
    tf_g2.word_wrap = True

    p = tf_g2.paragraphs[0]
    p.text = "City Performance & Customer Age Demographics"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = PRIMARY_BLUE
    p.space_after = Pt(10)

    cities = [
        ("Giza", "12,765.63 M", "14.50%", "43.98 yrs"),
        ("Tanta", "8,396.51 M", "9.54%", "43.97 yrs"),
        ("Aswan", "8,384.64 M", "9.52%", "44.04 yrs"),
        ("Luxor", "8,381.98 M", "9.52%", "44.01 yrs"),
        ("Mansoura", "8,372.50 M", "9.51%", "44.01 yrs"),
        ("Cairo", "8,366.71 M", "9.50%", "44.04 yrs"),
        ("Alexandria", "8,366.70 M", "9.50%", "44.01 yrs"),
        ("Suez", "8,360.70 M", "9.50%", "43.99 yrs"),
        ("Ismailia", "8,346.28 M", "9.48%", "44.03 yrs"),
        ("Port Said", "8,303.73 M", "9.43%", "44.00 yrs")
    ]
    for c_name, c_rev, c_pct, c_age in cities:
        pc = tf_g2.add_paragraph()
        pc.text = f"• {c_name.ljust(12)}: {c_rev.rjust(12)} EGP ({c_pct}) | Avg Age: {c_age}"
        pc.font.name = "Consolas"
        pc.font.size = Pt(10)
        pc.font.color.rgb = TEXT_DARK
        pc.space_after = Pt(2)

    # Right Card: Geo Insights
    add_card(s9, Inches(7.6), Inches(1.4), Inches(4.933), Inches(5.6))
    tb_gi2 = s9.shapes.add_textbox(Inches(7.8), Inches(1.55), Inches(4.5), Inches(5.2))
    tf_gi2 = tb_gi2.text_frame
    tf_gi2.word_wrap = True

    p = tf_gi2.paragraphs[0]
    p.text = "Geographic Market Observations"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = ACCENT_ORANGE
    p.space_after = Pt(10)

    geo_insights = [
        ("📍 Giza's Commercial Leadership", "Giza dominates with 12.77 Billion EGP (14.50% market share) and 679K orders, serving as the commercial epicenter."),
        ("🌐 Balanced Regional Penetration", "Remarkable equilibrium across the remaining 9 governorates (~9.5% share each). Delta (Tanta, Mansoura) and Upper Egypt (Aswan, Luxor) exhibit purchasing power identical to Cairo."),
        ("👥 Homogeneous Age Profile", "The average customer age is virtually identical across all governorates (~44.0 years), indicating nationwide digital demographic maturity."),
        ("🚚 Uniform Logistics", "Delivery turnaround averages 8.0 days across all cities, showing steady operational handling regardless of distance.")
    ]
    for gi_t, gi_d in geo_insights:
        p_t = tf_gi2.add_paragraph()
        p_t.text = gi_t
        p_t.font.bold = True
        p_t.font.size = Pt(12)
        p_t.font.color.rgb = TEXT_DARK
        p_d = tf_gi2.add_paragraph()
        p_d.text = gi_d
        p_d.font.size = Pt(11)
        p_d.font.color.rgb = TEXT_MUTED
        p_d.space_after = Pt(6)

    # ==========================================
    # SLIDE 10: GroupBy Analysis III: Payment Methods, Quantities & Order Statuses
    # ==========================================
    s10 = prs.slides.add_slide(blank_layout)
    add_header(s10, "GroupBy Intelligence: Payments, Quantities & Fulfillment Health", "GroupBy Analysis - Q3, Q4 & Q6")

    # 3 Column Cards
    col_width = Inches(3.75)
    # Col 1: Payments
    add_card(s10, Inches(0.8), Inches(1.4), col_width, Inches(5.6))
    tb_c1 = s10.shapes.add_textbox(Inches(0.95), Inches(1.55), col_width - Inches(0.3), Inches(5.2))
    tf1 = tb_c1.text_frame
    tf1.word_wrap = True
    p = tf1.paragraphs[0]
    p.text = "Payment Instruments (Q3)"
    p.font.bold = True
    p.font.size = Pt(14)
    p.font.color.rgb = PRIMARY_BLUE
    p.space_after = Pt(8)

    pay_data = [
        ("Credit Card", "20.48 B", "18,836 EGP"),
        ("Wallet", "16.92 B", "18,832 EGP"),
        ("Debit Card", "16.89 B", "18,816 EGP"),
        ("Cash", "16.89 B", "18,830 EGP"),
        ("Bank Transfer", "16.87 B", "18,789 EGP")
    ]
    for p_name, p_tot, p_avg in pay_data:
        p_p = tf1.add_paragraph()
        p_p.text = f"• {p_name}:\n  Total: {p_tot} | Avg: {p_avg}"
        p_p.font.size = Pt(11)
        p_p.font.color.rgb = TEXT_DARK
        p_p.space_after = Pt(4)
    p_take = tf1.add_paragraph()
    p_take.text = "\n💡 Key Finding:\nAverage order value is identical (~18,820 EGP) regardless of payment type, proving equal spending propensity across digital & cash channels."
    p_take.font.size = Pt(10.5)
    p_take.font.color.rgb = TEXT_MUTED

    # Col 2: Quantities
    add_card(s10, Inches(4.8), Inches(1.4), col_width, Inches(5.6))
    tb_c2 = s10.shapes.add_textbox(Inches(4.95), Inches(1.55), col_width - Inches(0.3), Inches(5.2))
    tf2 = tb_c2.text_frame
    tf2.word_wrap = True
    p = tf2.paragraphs[0]
    p.text = "Quantities Sold (Q4)"
    p.font.bold = True
    p.font.size = Pt(14)
    p.font.color.rgb = ACCENT_GREEN
    p.space_after = Pt(8)

    qty_data = [
        ("Clothing", "3,086,099", "21.98%"),
        ("Electronics", "2,801,942", "19.96%"),
        ("Home & Kitchen", "2,530,964", "18.03%"),
        ("Beauty", "1,688,727", "12.03%"),
        ("Books", "1,402,191", "9.99%"),
        ("Sports", "1,401,199", "9.98%"),
        ("Toys", "1,124,139", "8.01%")
    ]
    for q_name, q_cnt, q_pct in qty_data:
        p_q = tf2.add_paragraph()
        p_q.text = f"• {q_name}: {q_cnt} ({q_pct})"
        p_q.font.size = Pt(11)
        p_q.font.color.rgb = TEXT_DARK
        p_q.space_after = Pt(2)
    p_take2 = tf2.add_paragraph()
    p_take2.text = "\n💡 Key Finding:\nTotal volume: 14.04M units. Average basket size is exactly 3.0 units across all categories."
    p_take2.font.size = Pt(10.5)
    p_take2.font.color.rgb = TEXT_MUTED

    # Col 3: Order Status
    add_card(s10, Inches(8.8), Inches(1.4), col_width, Inches(5.6))
    tb_c3 = s10.shapes.add_textbox(Inches(8.95), Inches(1.55), col_width - Inches(0.3), Inches(5.2))
    tf3 = tb_c3.text_frame
    tf3.word_wrap = True
    p = tf3.paragraphs[0]
    p.text = "Fulfillment Status (Q6)"
    p.font.bold = True
    p.font.size = Pt(14)
    p.font.color.rgb = ACCENT_ORANGE
    p.space_after = Pt(8)

    status_data = [
        ("Delivered", "3,212,581", "68.67%"),
        ("Shipped", "549,328", "11.74%"),
        ("Processing", "457,665", "9.78%"),
        ("Cancelled", "274,850", "5.88%"),
        ("Returned", "183,573", "3.92%")
    ]
    for s_name, s_cnt, s_pct in status_data:
        p_s = tf3.add_paragraph()
        p_s.text = f"• {s_name}: {s_cnt} ({s_pct})"
        p_s.font.size = Pt(11)
        p_s.font.color.rgb = TEXT_DARK
        p_s.space_after = Pt(2)
    p_take3 = tf3.add_paragraph()
    p_take3.text = "\n💡 Key Finding:\nCombined cancellation + return rate is under 10%, indicating excellent fulfillment health and catalog quality."
    p_take3.font.size = Pt(10.5)
    p_take3.font.color.rgb = TEXT_MUTED

    # ==========================================
    # SLIDE 11: Pandas Visualizations (Part 1): Revenue & Monthly Trend
    # ==========================================
    s11 = prs.slides.add_slide(blank_layout)
    add_header(s11, "Pandas Visualizations: Revenue Share & Macro Monthly Trajectory", "Visualizations - Pandas Suite (1/2)")

    # 2 Charts side by side
    img1_path = os.path.join(img_dir, 'pandas_1_category_revenue.png')
    img2_path = os.path.join(img_dir, 'pandas_2_monthly_trend.png')

    if os.path.exists(img1_path):
        add_card(s11, Inches(0.8), Inches(1.4), Inches(5.7), Inches(4.2))
        s11.shapes.add_picture(img1_path, Inches(0.9), Inches(1.5), width=Inches(5.5))
        # Caption / Insight
        tb = s11.shapes.add_textbox(Inches(0.8), Inches(5.7), Inches(5.7), Inches(1.4))
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = "📊 Chart 1 Insight (Total Sales by Category):"
        p.font.bold = True
        p.font.size = Pt(11.5)
        p.font.color.rgb = PRIMARY_BLUE
        p2 = tf.add_paragraph()
        p2.text = "Electronics commands an overwhelming 59.25 Billion EGP (67.3% share), dwarfing all other sectors. Built using Pandas df.groupby().plot(kind='barh')."
        p2.font.size = Pt(10.5)
        p2.font.color.rgb = TEXT_DARK

    if os.path.exists(img2_path):
        add_card(s11, Inches(6.8), Inches(1.4), Inches(5.733), Inches(4.2))
        s11.shapes.add_picture(img2_path, Inches(6.9), Inches(1.5), width=Inches(5.533))
        tb2 = s11.shapes.add_textbox(Inches(6.8), Inches(5.7), Inches(5.733), Inches(1.4))
        tf2 = tb2.text_frame
        tf2.word_wrap = True
        p = tf2.paragraphs[0]
        p.text = "📈 Chart 2 Insight (Monthly Revenue Trajectory):"
        p.font.bold = True
        p.font.size = Pt(11.5)
        p.font.color.rgb = PRIMARY_BLUE
        p2 = tf2.add_paragraph()
        p2.text = "Revenue demonstrates exceptional macro stability across 2022-2025, consistently averaging ~1.83 Billion EGP monthly. Plotted via resample('ME').plot(kind='line')."
        p2.font.size = Pt(10.5)
        p2.font.color.rgb = TEXT_DARK

    # ==========================================
    # SLIDE 12: Pandas Visualizations (Part 2): Quantity & Age Distribution
    # ==========================================
    s12 = prs.slides.add_slide(blank_layout)
    add_header(s12, "Pandas Visualizations: Physical Volume & Demographic Profile", "Visualizations - Pandas Suite (2/2)")

    img3_path = os.path.join(img_dir, 'pandas_3_category_quantity.png')
    img4_path = os.path.join(img_dir, 'pandas_4_age_histogram.png')

    if os.path.exists(img3_path):
        add_card(s12, Inches(0.8), Inches(1.4), Inches(5.7), Inches(4.2))
        s12.shapes.add_picture(img3_path, Inches(0.9), Inches(1.5), width=Inches(5.5))
        tb = s12.shapes.add_textbox(Inches(0.8), Inches(5.7), Inches(5.7), Inches(1.4))
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = "📦 Chart 3 Insight (Units Sold by Category):"
        p.font.bold = True
        p.font.size = Pt(11.5)
        p.font.color.rgb = ACCENT_GREEN
        p2 = tf.add_paragraph()
        p2.text = "Clothing leads physical volume with 3.08M units, followed by Electronics (2.80M) and Home & Kitchen (2.53M). Plotted using Pandas .plot(kind='bar')."
        p2.font.size = Pt(10.5)
        p2.font.color.rgb = TEXT_DARK

    if os.path.exists(img4_path):
        add_card(s12, Inches(6.8), Inches(1.4), Inches(5.733), Inches(4.2))
        s12.shapes.add_picture(img4_path, Inches(6.9), Inches(1.5), width=Inches(5.533))
        tb2 = s12.shapes.add_textbox(Inches(6.8), Inches(5.7), Inches(5.733), Inches(1.4))
        tf2 = tb2.text_frame
        tf2.word_wrap = True
        p = tf2.paragraphs[0]
        p.text = "👥 Chart 4 Insight (Customer Age Distribution):"
        p.font.bold = True
        p.font.size = Pt(11.5)
        p.font.color.rgb = ACCENT_GREEN
        p2 = tf2.add_paragraph()
        p2.text = "Customer ages form a perfectly uniform distribution from 18 to 70 with median age of 44 years. Plotted via Pandas .plot(kind='hist', bins=26)."
        p2.font.size = Pt(10.5)
        p2.font.color.rgb = TEXT_DARK

    # ==========================================
    # SLIDE 13: Seaborn Visualizations (Part 1): Fulfillment & Age Density
    # ==========================================
    s13 = prs.slides.add_slide(blank_layout)
    add_header(s13, "Seaborn Visualizations: Fulfillment Pipeline & Age KDE Modeling", "Visualizations - Seaborn Suite (1/2)")

    simg1_path = os.path.join(img_dir, 'seaborn_1_order_status_count.png')
    simg2_path = os.path.join(img_dir, 'seaborn_2_age_kde.png')

    if os.path.exists(simg1_path):
        add_card(s13, Inches(0.8), Inches(1.4), Inches(5.7), Inches(4.2))
        s13.shapes.add_picture(simg1_path, Inches(0.9), Inches(1.5), width=Inches(5.5))
        tb = s13.shapes.add_textbox(Inches(0.8), Inches(5.7), Inches(5.7), Inches(1.4))
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = "🚚 Chart 5 Insight (Fulfillment Pipeline Count):"
        p.font.bold = True
        p.font.size = Pt(11.5)
        p.font.color.rgb = PRIMARY_BLUE
        p2 = tf.add_paragraph()
        p2.text = "68.7% Delivered fulfillment success. Active pipeline: 11.7% Shipped, 9.8% Processing. Low risk: 5.9% Cancelled, 3.9% Returned. Plotted via sns.countplot."
        p2.font.size = Pt(10.5)
        p2.font.color.rgb = TEXT_DARK

    if os.path.exists(simg2_path):
        add_card(s13, Inches(6.8), Inches(1.4), Inches(5.733), Inches(4.2))
        s13.shapes.add_picture(simg2_path, Inches(6.9), Inches(1.5), width=Inches(5.533))
        tb2 = s13.shapes.add_textbox(Inches(6.8), Inches(5.7), Inches(5.733), Inches(1.4))
        tf2 = tb2.text_frame
        tf2.word_wrap = True
        p = tf2.paragraphs[0]
        p.text = "📈 Chart 6 Insight (Statistical KDE Age Modeling):"
        p.font.bold = True
        p.font.size = Pt(11.5)
        p.font.color.rgb = PRIMARY_BLUE
        p2 = tf2.add_paragraph()
        p2.text = "Gaussian Kernel Density Estimation confirms flat, uniform purchasing propensity across all adult life stages. Plotted via sns.histplot(kde=True)."
        p2.font.size = Pt(10.5)
        p2.font.color.rgb = TEXT_DARK

    # ==========================================
    # SLIDE 14: Seaborn Visualizations (Part 2): AOV & Feature Correlation Heatmap
    # ==========================================
    s14 = prs.slides.add_slide(blank_layout)
    add_header(s14, "Seaborn Visualizations: Category AOV & Correlation Heatmap", "Visualizations - Seaborn Suite (2/2)")

    simg3_path = os.path.join(img_dir, 'seaborn_3_category_aov_barplot.png')
    simg4_path = os.path.join(img_dir, 'seaborn_4_correlation_heatmap.png')

    if os.path.exists(simg3_path):
        add_card(s14, Inches(0.8), Inches(1.4), Inches(5.7), Inches(4.2))
        s14.shapes.add_picture(simg3_path, Inches(0.9), Inches(1.5), width=Inches(5.5))
        tb = s14.shapes.add_textbox(Inches(0.8), Inches(5.7), Inches(5.7), Inches(1.4))
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = "💰 Chart 7 Insight (Average Order Value Ranking):"
        p.font.bold = True
        p.font.size = Pt(11.5)
        p.font.color.rgb = ACCENT_ORANGE
        p2 = tf.add_paragraph()
        p2.text = "Electronics AOV reaches 63,465 EGP, followed by Home & Kitchen (17,039 EGP) and Sports (11,339 EGP). Plotted via Seaborn sns.barplot."
        p2.font.size = Pt(10.5)
        p2.font.color.rgb = TEXT_DARK

    if os.path.exists(simg4_path):
        add_card(s14, Inches(6.8), Inches(1.4), Inches(5.733), Inches(4.2))
        s14.shapes.add_picture(simg4_path, Inches(6.9), Inches(1.5), width=Inches(5.533))
        tb2 = s14.shapes.add_textbox(Inches(6.8), Inches(5.7), Inches(5.733), Inches(1.4))
        tf2 = tb2.text_frame
        tf2.word_wrap = True
        p = tf2.paragraphs[0]
        p.text = "🔥 Chart 8 Insight (Correlation Matrix Heatmap):"
        p.font.bold = True
        p.font.size = Pt(11.5)
        p.font.color.rgb = ACCENT_ORANGE
        p2 = tf2.add_paragraph()
        p2.text = "Total amount is heavily driven by unit_price (r = 0.85) and quantity (r = 0.28). Age and delivery days have negligible impact on spend. Plotted via sns.heatmap."
        p2.font.size = Pt(10.5)
        p2.font.color.rgb = TEXT_DARK

    # ==========================================
    # SLIDE 15: Plotly Interactive Visualizations (Part 1): City Revenue & Payments
    # ==========================================
    s15 = prs.slides.add_slide(blank_layout)
    add_header(s15, "Plotly Visualizations: Interactive City Revenue & Payment Share", "Visualizations - Plotly Suite (1/2)")

    pimg1_path = os.path.join(img_dir, 'plotly_1_city_sales.png')
    pimg3_path = os.path.join(img_dir, 'plotly_3_payment_pie.png')

    if os.path.exists(pimg1_path):
        add_card(s15, Inches(0.8), Inches(1.4), Inches(5.7), Inches(4.2))
        s15.shapes.add_picture(pimg1_path, Inches(0.9), Inches(1.5), width=Inches(5.5))
        tb = s15.shapes.add_textbox(Inches(0.8), Inches(5.7), Inches(5.7), Inches(1.4))
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = "🏙️ Chart 9 Insight (Interactive City Sales):"
        p.font.bold = True
        p.font.size = Pt(11.5)
        p.font.color.rgb = PRIMARY_BLUE
        p2 = tf.add_paragraph()
        p2.text = "Giza is the revenue giant (12.77B EGP), while all other governorates generate a steady ~8.37B EGP each. Created with px.bar with rich tooltip inspection."
        p2.font.size = Pt(10.5)
        p2.font.color.rgb = TEXT_DARK

    if os.path.exists(pimg3_path):
        add_card(s15, Inches(6.8), Inches(1.4), Inches(5.733), Inches(4.2))
        s15.shapes.add_picture(pimg3_path, Inches(6.9), Inches(1.5), width=Inches(5.533))
        tb2 = s15.shapes.add_textbox(Inches(6.8), Inches(5.7), Inches(5.733), Inches(1.4))
        tf2 = tb2.text_frame
        tf2.word_wrap = True
        p = tf2.paragraphs[0]
        p.text = "💳 Chart 10 Insight (Payment Method Donut):"
        p.font.bold = True
        p.font.size = Pt(11.5)
        p.font.color.rgb = PRIMARY_BLUE
        p2 = tf2.add_paragraph()
        p2.text = "Credit Card takes 23.3% share (20.48B EGP), while Wallet, Cash, Debit, and Bank Transfer each hold ~19.2%. Created with px.pie(hole=0.45)."
        p2.font.size = Pt(10.5)
        p2.font.color.rgb = TEXT_DARK

    # ==========================================
    # SLIDE 16: Plotly Interactive Visualizations (Part 2): Time Slider & Sunburst
    # ==========================================
    s16 = prs.slides.add_slide(blank_layout)
    add_header(s16, "Plotly Visualizations: Time-Series Range Slider & Hierarchy Sunburst", "Visualizations - Plotly Suite (2/2)")

    pimg2_path = os.path.join(img_dir, 'plotly_2_monthly_trend_slider.png')
    pimg5_path = os.path.join(img_dir, 'plotly_5_category_sunburst.png')

    if os.path.exists(pimg2_path):
        add_card(s16, Inches(0.8), Inches(1.4), Inches(5.7), Inches(4.2))
        s16.shapes.add_picture(pimg2_path, Inches(0.9), Inches(1.5), width=Inches(5.5))
        tb = s16.shapes.add_textbox(Inches(0.8), Inches(5.7), Inches(5.7), Inches(1.4))
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = "⏱️ Chart 11 Insight (Interactive Time Range Slider):"
        p.font.bold = True
        p.font.size = Pt(11.5)
        p.font.color.rgb = ACCENT_CYAN
        p2 = tf.add_paragraph()
        p2.text = "Provides interactive zoom (6m, 1y, 2y, All) for dynamic granular time-series analysis across 48 months. Built via px.line with rangeslider_visible=True."
        p2.font.size = Pt(10.5)
        p2.font.color.rgb = TEXT_DARK

    if os.path.exists(pimg5_path):
        add_card(s16, Inches(6.8), Inches(1.4), Inches(5.733), Inches(4.2))
        s16.shapes.add_picture(pimg5_path, Inches(6.9), Inches(1.5), width=Inches(5.533))
        tb2 = s16.shapes.add_textbox(Inches(6.8), Inches(5.7), Inches(5.733), Inches(1.4))
        tf2 = tb2.text_frame
        tf2.word_wrap = True
        p = tf2.paragraphs[0]
        p.text = "☀️ Chart 12 Insight (Multi-Level Sunburst):"
        p.font.bold = True
        p.font.size = Pt(11.5)
        p.font.color.rgb = ACCENT_CYAN
        p2 = tf2.add_paragraph()
        p2.text = "Hierarchical drill-down from Category (inner ring) to Product SKUs (outer ring), exposing exact revenue contributions. Built via px.sunburst."
        p2.font.size = Pt(10.5)
        p2.font.color.rgb = TEXT_DARK

    # ==========================================
    # SLIDE 17: Key Findings & Commercial Insights
    # ==========================================
    s17 = prs.slides.add_slide(blank_layout)
    add_header(s17, "Executive Summary: Core Findings & Commercial Insights", "Synthesis & Insights")

    add_card(s17, Inches(0.8), Inches(1.4), Inches(11.733), Inches(5.6))
    tb_kf = s17.shapes.add_textbox(Inches(1.1), Inches(1.6), Inches(11.1), Inches(5.2))
    tf_k = tb_kf.text_frame
    tf_k.word_wrap = True

    p = tf_k.paragraphs[0]
    p.text = "5 Strategic Pillars of E-Commerce Intelligence"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = PRIMARY_BLUE
    p.space_after = Pt(12)

    findings = [
        ("1. Electronics is the Engine of Gross Revenue", "Generating 59.25 Billion EGP (67.3% of platform gross merchandise value), driven by high average basket sizes (63,465 EGP). Any marginal gain in electronics conversion yields exponential revenue returns."),
        ("2. Clothing Drives High-Frequency Customer Acquisition", "Clothing captures 22% of all physical units sold (3.08M units) across 1M+ transactions. It serves as the primary top-of-funnel customer acquisition gateway."),
        ("3. Giza Outperforms Other Governorates by 52%", "Generating 12.77 Billion EGP compared to ~8.37 Billion EGP in other cities, Giza is the #1 geographic priority for local warehousing and express delivery."),
        ("4. Omnichannel Payment Maturity Across Egypt", "Credit Card captures 23.3% share, while Digital Wallets (19.2%), Debit (19.2%), Cash (19.2%), and Bank Transfer (19.2%) share equal footing, reflecting widespread digital financial adoption."),
        ("5. Stable Operational Fulfillment Benchmarks", "68.7% delivered order completion rate, low cancellation (5.88%), and low return rate (3.92%) indicate robust supply chain control.")
    ]
    for f_title, f_desc in findings:
        pf_t = tf_k.add_paragraph()
        pf_t.text = f_title
        pf_t.font.bold = True
        pf_t.font.size = Pt(12.5)
        pf_t.font.color.rgb = TEXT_DARK
        pf_d = tf_k.add_paragraph()
        pf_d.text = f"   {f_desc}"
        pf_d.font.size = Pt(11.5)
        pf_d.font.color.rgb = TEXT_MUTED
        pf_d.space_after = Pt(6)

    # ==========================================
    # SLIDE 18: Strategic Recommendations for Executive Leadership
    # ==========================================
    s18 = prs.slides.add_slide(blank_layout)
    add_header(s18, "Actionable Recommendations for Executive Leadership", "Strategic Roadmap")

    # 4 Quadrant Cards
    q_w, q_h = Inches(5.7), Inches(2.65)
    quads = [
        ("1. High-Ticket Electronics Financing & Warranty", "• Introduce Buy-Now-Pay-Later (BNPL) with 0% interest installments to accelerate electronics velocity.\n• Launch high-margin extended warranty attachments (target: +15% net profit margin).", Inches(0.8), Inches(1.4), PRIMARY_BLUE),
        ("2. Cross-Selling & Basket Expansion", "• Capitalize on Clothing's 1M+ transactions by embedding real-time Beauty & Accessories recommendation widgets at checkout.\n• Bundle complementary items (e.g. running shoes + water bottle).", Inches(6.8), Inches(1.4), ACCENT_GREEN),
        ("3. Regional Warehousing & Micro-Hubs", "• Construct high-capacity fulfillment micro-hubs in Giza and Upper Egypt (Aswan/Luxor) to cut delivery turnaround from 8.0 days down to 24-48 hours.\n• Establish local return inspection points.", Inches(0.8), Inches(4.35), ACCENT_ORANGE),
        ("4. Cashless Digital Wallet Incentives", "• Partner with Vodafone Cash, InstaPay, and local banks to offer 5% instant cashback for wallet checkouts.\n• Mitigate cash collection handling fees and failed delivery risks.", Inches(6.8), Inches(4.35), ACCENT_CYAN)
    ]
    for q_title, q_desc, q_left, q_top, q_col in quads:
        add_card(s18, q_left, q_top, q_w, q_h)
        bar = s18.shapes.add_shape(MSO_SHAPE.RECTANGLE, q_left, q_top, q_w, Inches(0.08))
        bar.fill.solid()
        bar.fill.fore_color.rgb = q_col
        bar.line.fill.background()

        tb = s18.shapes.add_textbox(q_left + Inches(0.2), q_top + Inches(0.15), q_w - Inches(0.4), q_h - Inches(0.3))
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = q_title
        p.font.bold = True
        p.font.size = Pt(13)
        p.font.color.rgb = TEXT_DARK
        p.space_after = Pt(6)

        for line in q_desc.split("\n"):
            pl = tf.add_paragraph()
            pl.text = line
            pl.font.size = Pt(11)
            pl.font.color.rgb = TEXT_MUTED
            pl.space_after = Pt(2)

    # ==========================================
    # SLIDE 19: Conclusion & Project Deliverables Summary
    # ==========================================
    s19 = prs.slides.add_slide(blank_layout)
    bg19 = s19.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
    bg19.fill.solid()
    bg19.fill.fore_color.rgb = BG_DARK
    bg19.line.fill.background()

    tb_c = s19.shapes.add_textbox(Inches(1.0), Inches(1.5), Inches(11.333), Inches(4.5))
    tfc = tb_c.text_frame
    tfc.word_wrap = True

    p = tfc.paragraphs[0]
    p.text = "PROJECT DELIVERABLES & CONCLUSION"
    p.font.bold = True
    p.font.size = Pt(14)
    p.font.color.rgb = ACCENT_CYAN
    p.space_after = Pt(10)

    p1 = tfc.add_paragraph()
    p1.text = "Ready for Academic & Executive Defense"
    p1.font.bold = True
    p1.font.size = Pt(28)
    p1.font.color.rgb = TEXT_WHITE
    p1.space_after = Pt(20)

    deliverables = [
        "✅ Cleaned Dataset (4,677,997 verified records with 0 nulls and 0 duplicates)",
        "✅ Comprehensive Jupyter Notebook (ECT.ipynb fully documented with step-by-step code and outputs)",
        "✅ 14 High-Resolution Visualizations (4 Pandas, 5 Seaborn, 5 Plotly charts + 5 Interactive HTML dashboards)",
        "✅ Executive GroupBy Analysis (Answering all 7 assigned analytical questions + yearly macro performance)",
        "✅ Professional 19-Slide PowerPoint Presentation (Formatted for 16:9 widescreen presentation)"
    ]
    for d in deliverables:
        pd = tfc.add_paragraph()
        pd.text = d
        pd.font.size = Pt(13)
        pd.font.color.rgb = RGBColor(226, 232, 240)
        pd.space_after = Pt(6)

    # Thank you footer
    p_thx = tfc.add_paragraph()
    p_thx.text = "\nThank You! Questions & Discussion Welcome."
    p_thx.font.bold = True
    p_thx.font.size = Pt(18)
    p_thx.font.color.rgb = ACCENT_GREEN

    # Save presentation
    ws_pptx_path = r'C:\Users\ELSAKR TECH\.gemini\antigravity\scratch\ecommerce_data_analysis\Ecommerce_Data_Analysis_Presentation.pptx'
    prs.save(ws_pptx_path)
    print(f"Saved workspace presentation to: {ws_pptx_path}")

    user_pptx_path = r'C:\Users\ELSAKR TECH\Downloads\Ecommerce\Ecommerce_Data_Analysis_Presentation.pptx'
    prs.save(user_pptx_path)
    print(f"Saved user presentation copy to: {user_pptx_path}")

if __name__ == '__main__':
    create_deck()
