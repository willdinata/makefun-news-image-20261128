#!/usr/bin/env python3
import os
from PIL import Image, ImageDraw, ImageFont

def main():
    # Canvas & Image Setup
    canvas_w, canvas_h = 1024, 1024
    img = Image.new("RGB", (canvas_w, canvas_h), (17, 20, 27)) # Surround #11141B
    draw = ImageDraw.Draw(img)

    # Sheet geometry
    sheet_x0, sheet_y0, sheet_x1, sheet_y1 = 12, 12, 1012, 1012
    sheet_w = sheet_x1 - sheet_x0
    sheet_h = sheet_y1 - sheet_y0
    
    # Draw sheet cream background with rounded corners
    sheet_cream = (247, 241, 228) # #F7F1E4
    draw.rounded_rectangle([sheet_x0, sheet_y0, sheet_x1, sheet_y1], radius=12, fill=sheet_cream)

    # Colors
    c_ink = (20, 24, 31)         # #14181F
    c_body = (58, 63, 69)        # #3A3F45
    c_muted_red = (166, 58, 46)  # #A63A2E
    c_hairline = (206, 196, 172) # #CEC4AC
    c_map_water = (206, 223, 233)# #CEDFE9
    c_map_land = (239, 227, 192) # #EFE3C0
    c_grey = (110, 115, 120)

    continent_colors = {
        "AMERICAS": (176, 58, 48),    # #B03A30
        "EUROPE": (46, 90, 136),      # #2E5A88
        "ME": (200, 127, 36),         # #C87F24
        "ASIA": (123, 94, 167),       # #7B5EA7
        "AFRICA": (55, 123, 84),      # #377B54
        "OCEANIA": (18, 128, 138),    # #12808A
        "GLOBAL": (14, 104, 112),     # #0E6870
        "GSPACE": (76, 76, 76),       # #4C4C4C
    }

    # Fonts
    font_dir = "assets/fonts"
    f_sans_bold = os.path.join(font_dir, "LiberationSans-Bold.ttf")
    f_sans_reg = os.path.join(font_dir, "LiberationSans-Regular.ttf")
    f_serif_bold = os.path.join(font_dir, "LiberationSerif-Bold.ttf")
    f_serif_reg = os.path.join(font_dir, "LiberationSerif-Regular.ttf")

    def get_font(path, size):
        try:
            return ImageFont.truetype(path, size)
        except Exception:
            return ImageFont.load_default()

    font_masthead = get_font(f_sans_bold, 9.5)
    font_headline = get_font(f_serif_bold, 34)
    font_stat = get_font(f_sans_bold, 9)
    font_time = get_font(f_sans_reg, 9)
    font_lead_head = get_font(f_serif_bold, 15)
    font_lead_desc = get_font(f_serif_reg, 9.5)
    font_lead_why = get_font(f_serif_reg, 8.5)
    font_tag = get_font(f_sans_bold, 9.5)
    font_chip = get_font(f_sans_bold, 7)
    font_source = get_font(f_serif_reg, 8)
    font_tile_head = get_font(f_serif_bold, 10.5)
    font_tile_desc = get_font(f_serif_reg, 8.5)
    font_tile_why = get_font(f_serif_reg, 7.5)
    font_also_item = get_font(f_serif_reg, 8.5)
    font_also_prefix = get_font(f_serif_bold, 8.5)
    font_map_header = get_font(f_sans_bold, 9.5)
    font_map_caption = get_font(f_serif_reg, 8)

    # Margins and content width
    left_x = 48
    right_x = 976
    w_total = right_x - left_x # 928

    y = 14

    # 1. MASTHEAD
    draw.text((left_x, y), "THE WORLD'S NEWS IN ONE PICTURE", fill=c_muted_red, font=font_masthead)
    right_text = "48 STORIES · 5 CONTINENTS · ALL FROM SATURDAY"
    bbox_rt = draw.textbbox((0, 0), right_text, font=font_masthead)
    rt_w = bbox_rt[2] - bbox_rt[0]
    draw.text((right_x - rt_w, y), right_text, fill=c_ink, font=font_masthead)
    y += 16

    # 2. DATE HEADLINE
    headline_text = "Saturday 28 November 2026"
    draw.text((left_x, y), headline_text, fill=c_ink, font=font_headline)
    y += 34
    draw.line([(left_x, y), (right_x, y)], fill=c_ink, width=2)
    y += 2
    draw.line([(left_x, y), (right_x, y)], fill=c_hairline, width=1)
    y += 4

    # 3. STAT STRIP
    stat_box_h = 16
    stats = [
        "162 — DRONES OVER UKRAINE",
        "1,246 — MOSCOW CLAIMS DOWNED",
        "$13.1BN — BLACK FRIDAY ONLINE",
        "$95.44 — BRENT CRUDE",
        "−50% — WLFI TOKEN OVERNIGHT"
    ]
    stat_gap = 4
    stat_w = (w_total - stat_gap * 4) // 5
    for i, st in enumerate(stats):
        bx = left_x + i * (stat_w + stat_gap)
        draw.rectangle([bx, y, bx + stat_w, y + stat_box_h], fill=(239, 233, 218))
        t_bbox = draw.textbbox((0, 0), st, font=font_stat)
        tw = t_bbox[2] - t_bbox[0]
        th = t_bbox[3] - t_bbox[1]
        tx = bx + (stat_w - tw) // 2
        ty = y + 2
        draw.text((tx, ty), st, fill=c_ink, font=font_stat)
    y += stat_box_h + 3

    # 4. TIMELINE RIBBON
    time_box_h = 15
    time_text = "OVERNIGHT · US DISABLES BLOCKADE RUNNER  ·  MORNING · 162 DRONES OVER UKRAINE  ·  AFTERNOON · NETANYAHU'S UNITY OFFER  ·  EVENING · M5.0 QUAKE OFF CALIFORNIA"
    draw.rectangle([left_x, y, right_x, y + time_box_h], fill=(239, 233, 218))
    t_bbox = draw.textbbox((0, 0), time_text, font=font_time)
    tw = t_bbox[2] - t_bbox[0]
    th = t_bbox[3] - t_bbox[1]
    tx = left_x + (w_total - tw) // 2
    ty = y + 2
    draw.text((tx, ty), time_text, fill=c_ink, font=font_time)
    y += time_box_h + 4

    # Helper for text wrapping
    def wrap(text, font, max_w):
        words = text.split()
        lines = []
        cur = []
        for w_word in words:
            test = " ".join(cur + [w_word])
            w_box = draw.textbbox((0, 0), test, font=font)
            if (w_box[2] - w_box[0]) <= max_w or not cur:
                cur.append(w_word)
            else:
                lines.append(" ".join(cur))
                cur = [w_word]
        if cur:
            lines.append(" ".join(cur))
        return lines

    def load_crop_img(path, tw, th):
        try:
            im = Image.open(path).convert("RGB")
            iw, ih = im.size
            ta = tw / th
            ia = iw / ih
            if ia > ta:
                nw = int(ih * ta)
                off = (iw - nw) // 2
                im = im.crop((off, 0, off + nw, ih))
            else:
                nh = int(iw / ta)
                off = (ih - nh) // 2
                im = im.crop((0, off, iw, off + nh))
            return im.resize((tw, th), Image.Resampling.LANCZOS)
        except Exception:
            return Image.new("RGB", (tw, th), (200, 200, 200))

    # 5. LEADS ROW (3 columns)
    leads_data = [
        (1, "MIDDLE EAST · ISRAEL POLITICS", "ME", "CONFIRMED", "Reuters", "JERUSALEM · ROTATION OFFER",
         "Netanyahu offers Eisenkot first turn in unity government",
         "Facing a coalition threat, Netanyahu said rival Gadi Eisenkot could serve first in a rotation unity government, forgoing the largest-party principle and citing existential danger.",
         "Why it matters: Israel's government could change hands without an election.", "lead1.jpg"),
        (2, "ASIA · AFGHANISTAN", "ASIA", "REPORTED", "OneTurn · officials", "ASADABAD, KUNAR · SCHOOL BLAST",
         "Blast beside Kunar school kills 10 students",
         "An explosion next to a primary and middle school in Asadabad, Kunar province, killed 10 students and wounded about 110 people on Saturday.",
         "Why it matters: children were the victims in one of the year's deadliest school attacks.", "lead2.jpg"),
        (3, "ASIA · MYANMAR", "ASIA", "REPORTED", "Reuters · witnesses", "MYANMAR · AIRSTRIKES",
         "Junta airstrikes kill dozens, wedding party hit",
         "Military airstrikes over several days killed dozens of civilians across Myanmar; about 20 people died when a wedding venue was hit in the northeast.",
         "Why it matters: the civil war's air campaign keeps striking civilian gatherings.", "lead3.jpg"),
    ]

    lead_gap = 12
    lead_w = (w_total - lead_gap * 2) // 3 # 301
    lead_photo_h = 92
    lead_y_start = y

    lead_rendered = []
    max_lead_h = 0
    for item in leads_data:
        lid, tag, cont, conf, src, ribbon, headline, desc, why, asset_fn = item
        hlines = wrap(headline, font_lead_head, lead_w)
        dlines = wrap(desc, font_lead_desc, lead_w)
        wlines = wrap(why, font_lead_why, lead_w)
        
        block_h = lead_photo_h + 3 + 12 + 3 + len(hlines)*15 + 2 + len(dlines)*11 + 2 + len(wlines)*10
        if block_h > max_lead_h:
            max_lead_h = block_h
        lead_rendered.append((item, hlines, dlines, wlines, block_h))

    for idx, (item, hlines, dlines, wlines, block_h) in enumerate(lead_rendered):
        lid, tag, cont, conf, src, ribbon, headline, desc, why, asset_fn = item
        cc = continent_colors.get(cont, (100, 100, 100))
        bx = left_x + idx * (lead_w + lead_gap)
        by = lead_y_start

        # Photo panel
        p_img = load_crop_img(os.path.join("assets", asset_fn), lead_w, lead_photo_h)
        img.paste(p_img, (bx, by))
        ribbon_h = 14
        draw.rectangle([bx, by + lead_photo_h - ribbon_h, bx + lead_w, by + lead_photo_h], fill=cc)
        r_bbox = draw.textbbox((0, 0), ribbon, font=font_tag)
        rw = r_bbox[2] - r_bbox[0]
        rh = r_bbox[3] - r_bbox[1]
        draw.text((bx + (lead_w - rw) // 2, by + lead_photo_h - ribbon_h + (ribbon_h - rh)//2 - 1), ribbon, fill=(255, 255, 255), font=font_tag)

        cy = by + lead_photo_h + 3

        # Tag line
        circ_r = 4.5
        draw.ellipse([bx, cy + 1, bx + circ_r * 2, cy + 1 + circ_r * 2], fill=cc)
        n_bbox = draw.textbbox((0, 0), str(lid), font=font_chip)
        nw = n_bbox[2] - n_bbox[0]
        nh = n_bbox[3] - n_bbox[1]
        draw.text((bx + circ_r - nw // 2, cy + 1 + circ_r - nh // 2 - 1), str(lid), fill=(255, 255, 255), font=font_chip)

        tx = bx + circ_r * 2 + 4
        draw.text((tx, cy), tag, fill=cc, font=font_tag)

        # confidence chip & source
        tag_w = draw.textbbox((0, 0), tag, font=font_tag)[2] - draw.textbbox((0, 0), tag, font=font_tag)[0]
        chip_x = tx + tag_w + 4
        chip_w = draw.textbbox((0, 0), conf, font=font_chip)[2] - draw.textbbox((0, 0), conf, font=font_chip)[0] + 4
        chip_h = 10
        draw.rounded_rectangle([chip_x, cy, chip_x + chip_w, cy + chip_h], radius=2, fill=cc)
        draw.text((chip_x + 2, cy + 1), conf, fill=(255, 255, 255), font=font_chip)

        src_w = draw.textbbox((0, 0), src, font=font_source)[2] - draw.textbbox((0, 0), src, font=font_source)[0]
        draw.text((bx + lead_w - src_w, cy + 1), src, fill=c_grey, font=font_source)

        cy += 13

        # Headline
        for hl in hlines[:3]:
            draw.text((bx, cy), hl, fill=c_ink, font=font_lead_head)
            cy += 15
        cy += 2

        # Description
        for dl in dlines[:4]:
            draw.text((bx, cy), dl, fill=c_body, font=font_lead_desc)
            cy += 11
        cy += 2

        # Why line
        for wl in wlines[:1]:
            draw.text((bx, cy), wl, fill=c_muted_red, font=font_lead_why)

    y += max_lead_h + 4
    draw.line([(left_x, y), (right_x, y)], fill=c_hairline, width=1)
    y += 4

    # 6. TILES GRID (Stories 4-13: 5 columns x 2 rows, row pitch 132)
    tiles_data = [
        (4, "MIDDLE EAST · GULF OF OMAN", "ME", "CONFIRMED", "Reuters · CENTCOM", "GULF OF OMAN · BLOCKADE RUNNER STOPPED",
         "US disables ship accused of running Iran blockade",
         "US forces fired on and disabled the Palau-flagged Pacific Archer in the Gulf of Oman after warnings, saying it tried to breach the blockade of Iran.",
         "Why: the blockade is now enforced by fire, not just inspection.", "tile4.jpg"),
        (5, "MIDDLE EAST · RED SEA", "ME", "CLAIM", "Saudi stmt · Houthi media", "RIYADH · MISSILES INTERCEPTED",
         "Houthis and Saudi Arabia trade attacks",
         "Saudi Arabia said it intercepted missiles on Saturday, including a cruise missile aimed at Riyadh; the Houthis claimed attacks on Riyadh airport, a Jazan refinery and two power stations.",
         "Why: the Red Sea war is reaching the Saudi capital again.", "tile5.jpg"),
        (6, "EUROPE · UKRAINE WAR", "EUROPE", "REPORTED", "Reuters · The Hear", "UKRAINE · 162 DRONES OVERNIGHT",
         "Mass drone night: 162 in, 1,246 claimed downed",
         "Ukraine reported 162 drones incoming overnight, with strikes on Dnipro, Bila Tserkva and Kremenchuk; Nizhyn's rescue ended with seven dead, and Moscow claimed a near-record 1,246 drones downed.",
         "Why: both sides are scaling the drone war to record size.", "tile6.jpg"),
        (7, "MIDDLE EAST · GAZA", "ME", "REPORTED", "MSF · The Hear", "GAZA CITY · CLINIC FIRE",
         "Fire kills eight at Gaza clinic, two MSF guards",
         "An overnight fire west of Gaza City killed eight people, including two guards at a Doctors Without Borders clinic; MSF demanded accountability.",
         "Why: even aid sites are no longer spared in Gaza.", "tile7.jpg"),
        (8, "N. AMERICA · US POLITICS", "AMERICAS", "REPORTED", "Reuters", "WASHINGTON · NO PIVOT",
         "Trump holds his course after midterm rebuke",
         "After voters gave Democrats House and Senate majorities in the midterms, Trump was reported sticking to his agenda, with no pivot expected.",
         "Why: a rebuked presidency is choosing confrontation over reset.", "tile8.jpg"),
        (9, "N. AMERICA · EARTHQUAKE", "AMERICAS", "CONFIRMED", "The Hear · local media", "MANHATTAN BEACH · MAGNITUDE 5.0",
         "Quake off California shatters glass at LAX",
         "A magnitude-5.0 quake off Manhattan Beach, a second large shock and dozens of aftershocks shattered glass at Los Angeles airport and forced a Delta jet to abort its landing.",
         "Why: a warning shot for California's overdue big one.", "tile9.jpg"),
        (10, "N. AMERICA · WEATHER RECOVERY", "AMERICAS", "CONFIRMED", "The Hear · AP", "NEW YORK · PARADE DO-OVER",
         "Macy's 100th parade runs two days late",
         "Power was restored to hundreds of thousands after the nor'easter, and Macy's 100th parade staged its first-ever weather-delayed do-over on Saturday: 100 balloons and 1,000 clowns.",
         "Why: a century-old tradition met a storm it could not beat.", "tile10.jpg"),
        (11, "US · BLACK FRIDAY", "AMERICAS", "OFFICIAL", "Adobe via Reuters", "US · ONLINE RECORD $13.1BN",
         "Black Friday online spend jumps 11% to a record",
         "US online spending rose 11% to $13.1 billion on Black Friday, Adobe Analytics said, as shoppers snapped up toys and AI-powered gadgets and stocked up on essentials.",
         "Why: consumers keep spending despite inflation squeezing budgets.", "tile11.jpg"),
        (12, "US · CRYPTO", "AMERICAS", "REPORTED", "Reuters", "WLFI · DOWN ~50% OVERNIGHT",
         "Trump-backed World Liberty token halves overnight",
         "The token of Trump family-backed World Liberty Financial lost around 50% of its value overnight, underlining the volatility of politically linked crypto assets.",
         "Why: political branding is not price protection in crypto.", "tile12.jpg"),
        (13, "EUROPE · SPAIN", "EUROPE", "CONFIRMED", "Reuters · El País", "MADRID · SNAP VOTE SUNDAY",
         "Spain votes Sunday with the right ahead",
         "Spain holds a snap general election on Sunday; final polls put the conservative PP and far-right Vox on course to replace Socialist Prime Minister Pedro Sánchez.",
         "Why: Europe's fourth-largest economy may swing right.", "tile13.jpg"),
    ]

    tile_cols = 5
    tile_gap = 8
    tile_w = (w_total - tile_gap * (tile_cols - 1)) // tile_cols # 178
    tile_photo_h = 38
    tile_row_pitch = 132
    tiles_y_start = y

    for idx, t_item in enumerate(tiles_data):
        row = idx // tile_cols
        col = idx % tile_cols
        bx = left_x + col * (tile_w + tile_gap)
        by = tiles_y_start + row * tile_row_pitch

        lid, tag, cont, conf, src, ribbon, headline, desc, why, asset_fn = t_item
        cc = continent_colors.get(cont, (100, 100, 100))

        tp_img = load_crop_img(os.path.join("assets", asset_fn), tile_w, tile_photo_h)
        img.paste(tp_img, (bx, by))
        rib_h = 11
        draw.rectangle([bx, by + tile_photo_h - rib_h, bx + tile_w, by + tile_photo_h], fill=cc)
        r_bbox = draw.textbbox((0, 0), ribbon, font=font_chip)
        rw = r_bbox[2] - r_bbox[0]
        rh = r_bbox[3] - r_bbox[1]
        draw.text((bx + (tile_w - rw)//2, by + tile_photo_h - rib_h + (rib_h - rh)//2 - 1), ribbon, fill=(255, 255, 255), font=font_chip)

        ty = by + tile_photo_h + 2

        circ_r = 4
        draw.ellipse([bx, ty + 1, bx + circ_r * 2, ty + 1 + circ_r * 2], fill=cc)
        n_bbox = draw.textbbox((0, 0), str(lid), font=font_chip)
        nw = n_bbox[2] - n_bbox[0]
        nh = n_bbox[3] - n_bbox[1]
        draw.text((bx + circ_r - nw // 2, ty + 1 + circ_r - nh // 2 - 1), str(lid), fill=(255, 255, 255), font=font_chip)

        tx = bx + circ_r * 2 + 3
        draw.text((tx, ty), tag, fill=cc, font=font_chip)

        ty += 9

        hlines = wrap(headline, font_tile_head, tile_w)
        for hl in hlines[:3]:
            draw.text((bx, ty), hl, fill=c_ink, font=font_tile_head)
            ty += 11

        dlines = wrap(desc, font_tile_desc, tile_w)
        for dl in dlines[:3]:
            draw.text((bx, ty), dl, fill=c_body, font=font_tile_desc)
            ty += 9.5

        wlines = wrap(why, font_tile_why, tile_w)
        for wl in wlines[:1]:
            draw.text((bx, ty), wl, fill=c_muted_red, font=font_tile_why)

    y = tiles_y_start + 272
    draw.line([(left_x, y), (right_x, y)], fill=c_hairline, width=1)
    y += 4

    # 7. BOTTOM BAND
    bottom_y_start = y

    # a. MAP BLOCK (left, width 264)
    map_w = 264
    map_box_h = 152
    map_x = left_x
    map_y = bottom_y_start

    draw.text((map_x, map_y), "WHERE IT HAPPENED", fill=c_muted_red, font=font_map_header)
    map_y_box = map_y + 12
    draw.rectangle([map_x, map_y_box, map_x + map_w, map_y_box + map_box_h], fill=c_map_water)

    def lonlat_to_xy(lon, lat):
        mx = map_x + (lon + 180.0) / 360.0 * map_w
        my = map_y_box + (90.0 - lat) / 180.0 * map_box_h
        return (mx, my)

    continents_poly = [
        # North America (with Hudson Bay notch & Florida)
        [(-168, 65), (-140, 70), (-110, 70), (-95, 70), (-92, 58), (-80, 58), (-75, 45), (-81, 30), (-80, 25), (-82, 25), (-78, 30), (-97, 16), (-115, 32), (-128, 50), (-168, 60)],
        # South America (separate & tapering)
        [(-80, 12), (-35, 12), (-35, -55), (-75, -55), (-80, -8)],
        # Africa (with the Horn)
        [(-17, 37), (10, 37), (35, 32), (51, 12), (40, -10), (30, -35), (10, -35), (5, 5), (-5, 5), (-17, 15)],
        # Eurasia (with India and SE-Asia peninsulas)
        [(-10, 72), (40, 72), (70, 75), (140, 70), (170, 65), (150, 45), (140, 10), (105, 10), (95, 5), (78, 8), (72, 8), (77, 30), (70, 40), (40, 36), (10, 36)],
        # Australia
        [(113, -11), (153, -11), (153, -39), (113, -39)]
    ]
    for poly in continents_poly:
        pts = [lonlat_to_xy(lon, lat) for lon, lat in poly]
        draw.polygon(pts, fill=c_map_land)

    all_stories_loc = [
        (1, 35.2, 31.8, "ME"), (2, 71.1, 34.9, "ASIA"), (3, 96.2, 21.9, "ASIA"),
        (4, 58.5, 23.6, "ME"), (5, 46.7, 24.6, "ME"), (6, 31.5, 49.0, "EUROPE"),
        (7, 34.3, 31.5, "ME"), (8, -77.0, 38.9, "AMERICAS"), (9, -118.4, 33.9, "AMERICAS"),
        (10, -74.0, 40.7, "AMERICAS"), (11, -98.0, 39.0, "AMERICAS"), (12, -95.0, 37.0, "AMERICAS"),
        (13, -3.7, 40.4, "EUROPE")
    ]
    for sid, lon, lat, cont in all_stories_loc:
        px, py = lonlat_to_xy(lon, lat)
        cc = continent_colors.get(cont, (100, 100, 100))
        r = 5
        draw.ellipse([px - r, py - r, px + r, py + r], fill=cc, outline=(255, 255, 255), width=1)
        n_str = str(sid)
        nb = draw.textbbox((0, 0), n_str, font=font_chip)
        nw = nb[2] - nb[0]
        nh = nb[3] - nb[1]
        draw.text((px - nw//2, py - nh//2 - 1), n_str, fill=(255, 255, 255), font=font_chip)

    also_locs = [
        (14, 2.35, 48.85, "EUROPE"), (15, 13.7, 51.1, "EUROPE"), (16, 32.6, 0.3, "AFRICA"),
        (17, -93.6, 41.9, "AMERICAS"), (18, -99.1, 19.4, "AMERICAS"), (19, -0.3, 51.5, "EUROPE"),
        (20, -0.1, 51.5, "EUROPE"), (21, 37.6, 55.8, "GSPACE"), (22, 116.4, 39.9, "ASIA"),
        (23, 35.4, 31.9, "ME"), (24, 35.5, 33.9, "ME"), (25, 30.5, 50.45, "EUROPE"),
        (26, 51.4, 35.7, "ME"), (27, 44.4, 33.3, "ME"), (28, 2.4, 48.9, "EUROPE"),
        (29, 0.05, 51.6, "EUROPE"), (30, -0.12, 51.5, "GLOBAL"), (31, 121.6, 25.0, "ASIA"),
        (32, 139.7, 35.7, "ASIA"), (33, 5.3, 51.7, "EUROPE"), (34, 77.2, 28.6, "ASIA"),
        (35, 12.5, 41.9, "EUROPE"), (36, 35.2, 31.8, "ME"), (37, 35.6, 33.3, "ME"),
        (38, 37.6, 55.75, "EUROPE"), (39, 35.2, 31.9, "ME"), (40, 94.9, 21.2, "ASIA"),
        (41, 36.8, -1.3, "AFRICA"), (42, 31.6, 40.7, "ASIA"), (43, -74.0, 40.7, "AMERICAS"),
        (44, 116.4, 39.9, "ASIA"), (45, -1.1, 52.9, "EUROPE"), (46, 10.0, 53.6, "EUROPE"),
        (47, -118.2, 34.0, "AMERICAS"), (48, -79.5, 9.0, "AMERICAS")
    ]
    for aid, lon, lat, cont in also_locs:
        px, py = lonlat_to_xy(lon, lat)
        cc = continent_colors.get(cont, (100, 100, 100))
        r = 2
        draw.ellipse([px - r, py - r, px + r, py + r], fill=cc)

    map_bottom = map_y_box + map_box_h + 4
    draw.text((map_x, map_bottom), "Pins: stories 1–13 · dots: 14–48", fill=c_grey, font=font_map_caption)
    map_bottom += 10
    draw.text((map_x, map_bottom), "Americas · Europe · Middle East", fill=c_body, font=font_map_caption)
    map_bottom += 9
    draw.text((map_x, map_bottom), "Asia · Africa · Global & space", fill=c_body, font=font_map_caption)
    map_bottom += 11

    # BY THE NUMBERS box
    numbers_y = map_bottom + 8
    draw.rectangle([map_x, numbers_y, map_x + map_w, numbers_y + 178], fill=(239, 233, 218))
    draw.text((map_x + 10, numbers_y + 6), "BY THE NUMBERS", fill=c_muted_red, font=font_map_header)

    numbers_items = [
        ("162", "drones over Ukraine overnight"),
        ("1,246", "drones Moscow claims downed"),
        ("$13.1B", "Black Friday online spend, a record"),
        ("−50%", "WLFI token's fall overnight"),
        ("10", "students killed in the Kunar school blast"),
        ("110", "wounded in the same Kunar blast"),
        ("M5.0", "quake off Manhattan Beach, California"),
        ("$95.44", "Brent crude, per barrel"),
    ]

    font_num_fig = get_font(f_serif_bold, 16)
    font_num_label = get_font(f_sans_reg, 7.5)
    col_x = [map_x + 10, map_x + 137]
    row_y0 = numbers_y + 24

    for idx, (fig_str, label_str) in enumerate(numbers_items):
        r_idx = idx // 2
        c_idx = idx % 2
        cx = col_x[c_idx]
        row_y = row_y0 + r_idx * 38
        draw.text((cx, row_y), fig_str, fill=c_ink, font=font_num_fig)
        wlines = wrap(label_str, font_num_label, 117)[:2]
        label_y = row_y + 19
        for wl in wlines:
            draw.text((cx, label_y), wl, fill=c_body, font=font_num_label)
            label_y += 8.5

    map_bottom = numbers_y + 178

    # b. ALSO BLOCK (right of the map)
    also_x = map_x + map_w + 14
    also_w = right_x - also_x # 654
    also_y = bottom_y_start

    draw.text((also_x, also_y), "ALSO ON SATURDAY 28 NOVEMBER", fill=c_muted_red, font=font_map_header)
    also_y_content = also_y + 12

    also_items = [
        (14, "EUROPE", "Paris:", "S&P keeps France at A+ with a negative outlook; Lescure holds the 5% deficit target for 2027. (Reuters)"),
        (15, "EUROPE", "Dresden:", "The BSW congress rejects a sharper distancing from the AfD, breaking with the firewall. (The Hear)"),
        (16, "AFRICA", "Kampala:", "Uganda begins Africa's first trial of an mRNA Ebola vaccine. (OneTurn)"),
        (17, "AMERICAS", "Iowa:", "EPA tests find no lead in drinking water after the Army's detonation of old explosives. (Reuters)"),
        (18, "AMERICAS", "Mexico City:", "UN rapporteur Albanese arrives after Costa Rica barred her entry, drawing UN concern. (Reuters)"),
        (19, "EUROPE", "Football:", "Brentford thrash Manchester United 4–0; Wilson scores twice as Pochettino's home debut sours. (Reuters)"),
        (20, "EUROPE", "London:", "Princess Kate climbs mountains and fights cancer in an intimate new documentary. (Reuters)"),
        (21, "GSPACE", "Culture:", "A Russian AI model fills the void in Gogol's unfinished novel. (Reuters)"),
        (22, "ASIA", "Beijing:", "Premium puffer jackets meet resistance as sub-500-yuan down coats sell briskly. (Reuters)"),
        (23, "ME", "West Bank:", "Masked assailants beat East Jerusalem electricity workers near al-Mughayyir; four wounded. (The Hear)"),
        (24, "ME", "Beirut:", "Diplomacy centres on extending UNIFIL's mandate to avoid a stability vacuum. (The Hear)"),
        (25, "EUROPE", "Kyiv:", "A strike on power infrastructure damages a kindergarten in Solomianskyi district; a woman is killed. (The Hear)"),
        (26, "ME", "Tehran:", "The free-market dollar touches 300,000 tomans under blockade pressure; Tether trading halts. (The Hear)"),
        (27, "ME", "Baghdad:", "Iraq closes its border crossings with Iran and Syria as a security delegation visits Tehran. (The Hear)"),
        (28, "EUROPE", "Paris:", "44,500 people march against violence against women and the high cost of living. (The Hear)"),
        (29, "EUROPE", "London:", "A 16-year-old girl is killed in east London; a man, 48, is arrested at Stansted. (The Hear)"),
        (30, "GLOBAL", "London:", "Experts warn AI labs hold secret breakthroughs that could break bank encryption. (The Hear)"),
        (31, "ASIA", "Taipei:", "Taiwan votes locally: the DPP takes nine chief posts; Taipei's Chiang Wan-an is re-elected. (The Hear)"),
        (32, "ASIA", "Tokyo:", "Ilia Malinin wins the NHK Trophy men's title; Japan's Mone Chiba is second. (The Hear)"),
        (33, "EUROPE", "Den Bosch:", "The VVD congress votes down a liberal-course motion and backs leader Yeşilgöz. (The Hear)"),
        (34, "ASIA", "New Delhi:", "The DMK backs a delimitation plan lifting Lok Sabha seats to about 850, frozen to 2051. (The Hear)"),
        (35, "EUROPE", "Football:", "Lazio win at Torino and Inter beat Genoa in Serie A. (The Hear)"),
        (36, "ME", "Jerusalem:", "Ra'am leader Abbas says his party considers Hamas a terrorist organization. (The Hear)"),
        (37, "ME", "S. Lebanon:", "Israeli strikes hit Ali al-Taher; Bahrain summons Beirut's ambassador in protest. (The Hear)"),
        (38, "EUROPE", "Moscow:", "Officials say restoration designs for the Crimean Bridge have been approved. (The Hear)"),
        (39, "ME", "Ramallah:", "Eight countries urge the Palestinian Authority to hold elections by early 2027. (Reuters)"),
        (40, "ASIA", "Magway:", "A military airstrike on a village school kills at least 30 people, the opposition says. (Reuters)"),
        (41, "AFRICA", "Nairobi:", "A new report logs 913 banditry raids and 94 deaths this year, up 36%. (The Hear)"),
        (42, "ASIA", "Bolu:", "A minibus carrying 10 schoolgirls, lost overnight, is found stuck in mud; all are safe. (The Hear)"),
        (43, "AMERICAS", "New York:", "Wall Street ends its best week in over a year as AI fears ease. (AP)"),
        (44, "ASIA", "Beijing:", "China's industrial profits jump 20.1% in data released on Saturday. (NBS reports)"),
        (45, "EUROPE", "Football:", "Nottingham Forest beat Chelsea 3–2 in the Premier League. (LiveScore)"),
        (46, "EUROPE", "Football:", "Bayern are held 0–0 at Hamburg; captain Kimmich is sent off for a hair-pull. (TSN)"),
        (47, "AMERICAS", "Football:", "Son Heung-min scores twice as LAFC rout St. Louis City 4–1 in the MLS play-offs. (TSN)"),
        (48, "AMERICAS", "Football:", "Canada beat Panama to reach the 2027 Women's World Cup and the 2028 Olympics. (TSN)"),
    ]

    col1_items = [it for it in also_items if it[0] <= 30]
    col2_items = [it for it in also_items if it[0] > 30]

    col_w = (also_w - 12) // 2
    col1_x = also_x
    col2_x = also_x + col_w + 12

    def render_also_column(items, start_x, start_y):
        cur_y = start_y
        for aid, cont, prefix, line_text in items:
            cc = continent_colors.get(cont, (100, 100, 100))
            r = 3
            draw.ellipse([start_x, cur_y + 1, start_x + r * 2, cur_y + 1 + r * 2], fill=cc)
            n_str = str(aid)
            nb = draw.textbbox((0, 0), n_str, font=font_chip)
            nw = nb[2] - nb[0]
            nh = nb[3] - nb[1]
            draw.text((start_x + r - nw // 2, cur_y + 1 + r - nh // 2 - 1), n_str, fill=(255, 255, 255), font=font_chip)

            text_x = start_x + r * 2 + 4
            max_line_w = col_w - (text_x - start_x)

            words = line_text.split()
            w1_words = []
            rem_words = list(words)
            while rem_words:
                body_test = " ".join(w1_words + [rem_words[0]])
                pw = draw.textbbox((0, 0), prefix + " ", font=font_also_prefix)[2] - draw.textbbox((0, 0), prefix + " ", font=font_also_prefix)[0]
                bw = draw.textbbox((0, 0), body_test, font=font_also_item)[2] - draw.textbbox((0, 0), body_test, font=font_also_item)[0]
                if (pw + bw) <= max_line_w or not w1_words:
                    w1_words.append(rem_words.pop(0))
                else:
                    break
            
            w2_words = []
            while rem_words:
                body_test2 = " ".join(w2_words + [rem_words[0]])
                bw2 = draw.textbbox((0, 0), body_test2, font=font_also_item)[2] - draw.textbbox((0, 0), body_test2, font=font_also_item)[0]
                if bw2 <= max_line_w or not w2_words:
                    w2_words.append(rem_words.pop(0))
                else:
                    break

            draw.text((text_x, cur_y), prefix, fill=c_ink, font=font_also_prefix)
            pw = draw.textbbox((0, 0), prefix + " ", font=font_also_prefix)[2] - draw.textbbox((0, 0), prefix + " ", font=font_also_prefix)[0]
            draw.text((text_x + pw, cur_y), " ".join(w1_words), fill=c_body, font=font_also_item)
            cur_y += 8.6

            if w2_words:
                draw.text((text_x, cur_y), " ".join(w2_words), fill=c_body, font=font_also_item)
                cur_y += 8.6

            cur_y += 1.2
            draw.line([(start_x, cur_y), (start_x + col_w, cur_y)], fill=c_hairline, width=1)
            cur_y += 1.8
        return cur_y

    y_end_col1 = render_also_column(col1_items, col1_x, also_y_content)
    y_end_col2 = render_also_column(col2_items, col2_x, also_y_content)

    also_bottom = max(y_end_col1, y_end_col2)

    # c. DATE CHECK BOX
    date_check_y = also_bottom + 4
    date_check_lines = [
        "NOT SATURDAY: Kyiv missile strike & Italian technicians killed in Kuwait on Thu 26 Nov.",
        "Giza tanker fire, Tiangong docking & UK energy cap are Wed 25 Nov stories.",
        "Macy's parade scheduled for Thu 26 Nov — only its first Saturday do-over belongs today.",
    ]
    dc_w = also_w
    dc_x = also_x
    
    wrapped_dc_lines = []
    for dc_l in date_check_lines:
        wrapped_dc_lines.extend(wrap(dc_l, font_also_item, dc_w - 12))

    dc_h = len(wrapped_dc_lines) * 8.6 + 14
    draw.rectangle([dc_x, date_check_y, dc_x + dc_w, date_check_y + dc_h], outline=c_muted_red, width=1, fill=(253, 250, 242))
    
    draw.text((dc_x + 6, date_check_y + 3), "DATE CHECK", fill=c_muted_red, font=font_map_header)
    dc_text_y = date_check_y + 13
    for w_dc in wrapped_dc_lines:
        draw.text((dc_x + 6, dc_text_y), w_dc, fill=c_body, font=font_also_item)
        dc_text_y += 8.6

    band_end = max(map_bottom, date_check_y + dc_h)
    footer_y = band_end + 6

    # 8. FOOTER
    draw.line([(left_x, footer_y), (right_x, footer_y)], fill=c_hairline, width=1)
    footer_y += 4
    footer_left = "Every story here happened or was first reported on Saturday 28 November 2026. Contested claims are marked as claims."
    footer_right = "Sources: Reuters, AP, AFP, The Hear, OneTurn, MSF, Adobe. Original drawings."
    
    draw.text((left_x, footer_y), footer_left, fill=c_grey, font=font_source)
    fr_w = draw.textbbox((0, 0), footer_right, font=font_source)[2] - draw.textbbox((0, 0), footer_right, font=font_source)[0]
    draw.text((right_x - fr_w, footer_y), footer_right, fill=c_grey, font=font_source)
    footer_y += 10

    # Save output with optimize=True
    output_path = "entry.png"
    img.save(output_path, "PNG", optimize=True)

    # Acceptance checks & DIAG output
    print(f"DIAG band_end={band_end:.1f} footer_y={footer_y:.1f}")
    if footer_y + 12 > 1000:
        print("OVERFLOW")
    
    file_size = os.path.getsize(output_path)
    print(f"File size: {file_size} bytes")

if __name__ == "__main__":
    main()
