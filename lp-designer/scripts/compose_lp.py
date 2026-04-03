from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance, ImageChops
import numpy as np

W, H = 1080, 1920

FONT_SANS_BLACK  = "/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc"
FONT_SERIF_BLACK = "/usr/share/fonts/opentype/noto/NotoSerifCJK-Black.ttc"
FONT_SERIF_BOLD  = "/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc"

def load_font(path, size):
    return ImageFont.truetype(path, size)

def text_size(text, font):
    d = ImageDraw.Draw(Image.new("RGBA",(1,1)))
    bb = d.textbbox((0,0), text, font=font)
    return bb[2]-bb[0], bb[3]-bb[1]

def remove_white_bg(img, threshold=230):
    """白背景を透過に変換"""
    img = img.convert("RGBA")
    data = np.array(img)
    r, g, b, a = data[:,:,0], data[:,:,1], data[:,:,2], data[:,:,3]
    white_mask = (r > threshold) & (g > threshold) & (b > threshold)
    # エッジをソフトに
    from scipy.ndimage import distance_transform_edt
    dist = distance_transform_edt(white_mask)
    alpha_factor = np.clip(1.0 - dist / 8.0, 0, 1)
    data[:,:,3] = (a * alpha_factor).astype(np.uint8)
    data[white_mask & (dist == 0), 3] = 0
    return Image.fromarray(data)

def draw_gradient_text(canvas, text, font, x, y, colors, direction="vertical", anchor="la"):
    tmp = Image.new("RGBA", canvas.size, (0,0,0,0))
    d = ImageDraw.Draw(tmp)
    d.text((x, y), text, font=font, fill=(255,255,255,255), anchor=anchor)
    bbox = tmp.getbbox()
    if bbox is None:
        return
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    grad = Image.new("RGBA", (tw, th))
    gd = ImageDraw.Draw(grad)
    if direction == "horizontal":
        for i in range(tw):
            t = i / max(tw-1, 1)
            r = int(colors[0][0]*(1-t) + colors[1][0]*t)
            g = int(colors[0][1]*(1-t) + colors[1][1]*t)
            b = int(colors[0][2]*(1-t) + colors[1][2]*t)
            gd.line([(i,0),(i,th)], fill=(r,g,b,255))
    else:
        for i in range(th):
            t = i / max(th-1, 1)
            r = int(colors[0][0]*(1-t) + colors[1][0]*t)
            g = int(colors[0][1]*(1-t) + colors[1][1]*t)
            b = int(colors[0][2]*(1-t) + colors[1][2]*t)
            gd.line([(0,i),(tw,i)], fill=(r,g,b,255))
    mask_crop = tmp.crop(bbox)
    mask_alpha = mask_crop.split()[3]
    grad.putalpha(mask_alpha)
    canvas.paste(grad, (bbox[0], bbox[1]), grad)

def add_glow(canvas, text, font, x, y, glow_color, radii, anchor="la"):
    for r, alpha in radii:
        gl = Image.new("RGBA", canvas.size, (0,0,0,0))
        gd = ImageDraw.Draw(gl)
        gd.text((x, y), text, font=font, fill=(*glow_color, alpha), anchor=anchor)
        gl = gl.filter(ImageFilter.GaussianBlur(r))
        canvas.alpha_composite(gl)

def draw_fancy_text(canvas, text, font, x, y, grad_colors, glow_color, glow_radii=None, anchor="la"):
    if glow_radii is None:
        glow_radii = [(30, 80), (16, 130), (8, 160)]
    add_glow(canvas, text, font, x, y, glow_color, glow_radii, anchor)
    draw_gradient_text(canvas, text, font, x, y, grad_colors, direction="vertical", anchor=anchor)

def draw_capsule_badge(img, text, font, x, y):
    d = ImageDraw.Draw(img)
    tw, th = text_size(text, font)
    pad_x, pad_y = 30, 13
    rw = tw + pad_x*2
    rh = th + pad_y*2
    radius = rh // 2
    # グロー
    gl = Image.new("RGBA", img.size, (0,0,0,0))
    gd = ImageDraw.Draw(gl)
    gd.rounded_rectangle([x-6, y-6, x+rw+6, y+rh+6], radius=radius+6, fill=(0,220,255,60))
    gl = gl.filter(ImageFilter.GaussianBlur(10))
    img.alpha_composite(gl)
    # 背景
    d.rounded_rectangle([x, y, x+rw, y+rh], radius=radius, fill=(4, 8, 40, 215))
    # ボーダー（グラデーション風に2重）
    d.rounded_rectangle([x, y, x+rw, y+rh], radius=radius, outline=(0,180,220,180), width=1)
    d.rounded_rectangle([x+1, y+1, x+rw-1, y+rh-1], radius=radius-1, outline=(0,240,255,255), width=1)
    # テキスト
    d.text((x+pad_x, y+pad_y), text, font=font, fill=(255,255,255,255))
    return rw, rh

# ── 背景 ─────────────────────────────────────
bg = Image.open("/home/ubuntu/lp_bg.png").convert("RGBA").resize((W, H), Image.LANCZOS)
bg = ImageEnhance.Brightness(bg).enhance(0.68)

# 下部を少し暗く
dark_overlay = Image.new("RGBA", (W, H), (0,0,0,0))
for y_pos in range(H//2, H):
    t = (y_pos - H//2) / (H//2)
    alpha = int(t * 120)
    ImageDraw.Draw(dark_overlay).line([(0,y_pos),(W,y_pos)], fill=(0,0,10,alpha))
bg.alpha_composite(dark_overlay)

# ── 人物 ─────────────────────────────────────
person_src = Image.open("/home/ubuntu/lp_person.png").convert("RGBA")
ph = int(H * 0.70)
pw = int(person_src.width * ph / person_src.height)
person = person_src.resize((pw, ph), Image.LANCZOS)

arr = np.array(person).astype(float)
# 左フェード
fade_w = int(pw * 0.30)
for i in range(fade_w):
    arr[:, i, 3] *= (i / fade_w) ** 1.5
# 下フェード
fade_h = int(ph * 0.10)
for i in range(fade_h):
    arr[ph-fade_h+i, :, 3] *= (1 - i/fade_h)
person_faded = Image.fromarray(arr.astype(np.uint8))

px = W - pw + int(pw * 0.08)
py = int(H * 0.16)
bg.paste(person_faded, (px, py), person_faded)

# ── メダル（白背景除去）──────────────────────
try:
    from scipy.ndimage import distance_transform_edt
    medal_src = remove_white_bg(Image.open("/home/ubuntu/lp_medal.png"), threshold=220)
except:
    medal_src = Image.open("/home/ubuntu/lp_medal.png").convert("RGBA")
    data = np.array(medal_src)
    mask = (data[:,:,0]>220) & (data[:,:,1]>220) & (data[:,:,2]>220)
    data[mask, 3] = 0
    medal_src = Image.fromarray(data)

medal_size = int(W * 0.32)
medal = medal_src.resize((medal_size, medal_size), Image.LANCZOS)

# メダルにドロップシャドウ
shadow = Image.new("RGBA", (medal_size+60, medal_size+60), (0,0,0,0))
shadow_d = ImageDraw.Draw(shadow)
shadow_d.ellipse([24,36,medal_size+24,medal_size+36], fill=(0,0,0,140))
shadow = shadow.filter(ImageFilter.GaussianBlur(16))

# パネルに重なるように配置（パネルより上から始まり、パネルに食い込む）
PANEL_H_TMP = 185
panel_y_tmp = H - PANEL_H_TMP - 18
medal_x = W - medal_size - 20
medal_y = panel_y_tmp - int(medal_size * 0.55)  # パネルに半分食い込む
bg.paste(shadow, (medal_x-24, medal_y-10), shadow)
bg.paste(medal, (medal_x, medal_y), medal)

# ── テキストレイヤー ─────────────────────────
txt = Image.new("RGBA", (W, H), (0,0,0,0))

font_badge  = load_font(FONT_SANS_BLACK, 33)
font_main_a = load_font(FONT_SANS_BLACK, 122)  # AI共創
font_main_b = load_font(FONT_SANS_BLACK, 96)   # マーケティング
font_main_c = load_font(FONT_SANS_BLACK, 96)   # 特別勉強会
font_sub    = load_font(FONT_SANS_BLACK, 43)
font_inst1  = load_font(FONT_SERIF_BOLD, 35)
font_inst2  = load_font(FONT_SERIF_BLACK, 60)
font_date_n = load_font(FONT_SANS_BLACK, 108)
font_date_s = load_font(FONT_SANS_BLACK, 44)
font_panel1 = load_font(FONT_SANS_BLACK, 42)
font_panel2 = load_font(FONT_SANS_BLACK, 64)
font_medal  = load_font(FONT_SERIF_BLACK, 42)

LEFT = 54
CYAN = (0, 220, 255)
GOLD = (255, 210, 70)
WHITE = (255, 255, 255)

# ── バッジ ────────────────────────────────────
bw1, bh1 = draw_capsule_badge(txt, "SNS毎日投稿はもう不要", font_badge, LEFT, 48)
bw2, bh2 = draw_capsule_badge(txt, "わずか500フォロワーでも1000人集客を叶えた", font_badge, LEFT, 48+bh1+14)
badge_bot = 48 + bh1 + 14 + bh2 + 32

# ── メインタイトル ────────────────────────────
y = badge_bot

# 「AI共創」シアン→白
draw_fancy_text(txt, "AI共創", font_main_a, LEFT, y,
    grad_colors=[(0,230,255),(255,255,255)], glow_color=CYAN,
    glow_radii=[(32,70),(18,120),(9,160)])
_, h_a = text_size("AI共創", font_main_a)
y += h_a - 6

# 「マーケティング」白→シアン
draw_fancy_text(txt, "マーケティング", font_main_b, LEFT, y,
    grad_colors=[(255,255,255),(0,200,240)], glow_color=CYAN,
    glow_radii=[(24,60),(12,110),(6,150)])
_, h_b = text_size("マーケティング", font_main_b)
y += h_b - 6

# 「特別勉強会」ゴールド
draw_fancy_text(txt, "特別勉強会", font_main_c, LEFT, y,
    grad_colors=[(255,235,100),(255,165,20)], glow_color=(200,130,0),
    glow_radii=[(22,60),(11,110),(5,150)])
_, h_c = text_size("特別勉強会", font_main_c)
y += h_c + 22

# ── サブコピー ────────────────────────────────
sub_lines = ["経済力と家族時間を両立させた", "AIエージェント活用術を大公開"]
for line in sub_lines:
    add_glow(txt, line, font_sub, LEFT, y, CYAN, [(10,50),(5,90)])
    ImageDraw.Draw(txt).text((LEFT, y), line, font=font_sub, fill=(255,255,255,255))
    _, lh = text_size(line, font_sub)
    y += lh + 6
y += 18

# 区切り線
sep = Image.new("RGBA",(W,H),(0,0,0,0))
ImageDraw.Draw(sep).line([(LEFT, y),(LEFT+360, y)], fill=(0,220,255,160), width=2)
txt.alpha_composite(sep)
y += 18

# ── 講師情報 ──────────────────────────────────
d = ImageDraw.Draw(txt)
d.text((LEFT, y), "AIクリエイター", font=font_inst1, fill=(190,215,255,220))
_, hi1 = text_size("AIクリエイター", font_inst1)
y += hi1 + 8

draw_fancy_text(txt, "講師  瀬戸  潤", font_inst2, LEFT, y,
    grad_colors=[(255,255,255),(200,230,255)], glow_color=(100,160,255),
    glow_radii=[(14,50),(7,100)])
_, hi2 = text_size("講師  瀬戸  潤", font_inst2)
y += hi2 + 10

sep2 = Image.new("RGBA",(W,H),(0,0,0,0))
ImageDraw.Draw(sep2).line([(LEFT, y),(LEFT+420, y)], fill=(0,220,255,120), width=1)
txt.alpha_composite(sep2)
y += 20

# ── 日時 ─────────────────────────────────────
date_str = "10.15"
draw_fancy_text(txt, date_str, font_date_n, LEFT, y,
    grad_colors=[(255,235,100),(255,170,20)], glow_color=(190,120,0),
    glow_radii=[(26,60),(13,110),(6,150)])
dw, dh = text_size(date_str, font_date_n)

# MONDAY / 10:00-12:00 を右横に
sx = LEFT + dw + 22
sy = y + 16
d2 = ImageDraw.Draw(txt)
d2.text((sx, sy), "MONDAY", font=font_date_s, fill=(220,240,255,255))
_, mh = text_size("MONDAY", font_date_s)
d2.text((sx, sy+mh+8), "10:00-12:00", font=font_date_s, fill=(200,230,255,230))
y += dh + 20

# ── 下部パネル ────────────────────────────────
PANEL_H = 185
panel_y = H - PANEL_H - 18
panel_x = 18
panel_w = W - 36

# パネル背景
pl = Image.new("RGBA",(W,H),(0,0,0,0))
ImageDraw.Draw(pl).rounded_rectangle(
    [panel_x, panel_y, panel_x+panel_w, panel_y+PANEL_H],
    radius=20, fill=(3,5,28,218))
txt.alpha_composite(pl)

# 枠線グロー（3層）
for bw, ba, blur in [(10,35,6),(4,110,2),(2,230,0)]:
    bl = Image.new("RGBA",(W,H),(0,0,0,0))
    ImageDraw.Draw(bl).rounded_rectangle(
        [panel_x, panel_y, panel_x+panel_w, panel_y+PANEL_H],
        radius=20, outline=(0,220,255,ba), width=bw)
    if blur > 0:
        bl = bl.filter(ImageFilter.GaussianBlur(blur))
    txt.alpha_composite(bl)

# パネルテキスト
cx = panel_x + panel_w // 2
py1 = panel_y + 26
d3 = ImageDraw.Draw(txt)
d3.text((cx, py1), "参加者限定", font=font_panel1, fill=(210,230,255,215), anchor="mt")
_, ph1 = text_size("参加者限定", font_panel1)
py2 = py1 + ph1 + 10

draw_fancy_text(txt, "豪華10大特典", font_panel2, cx, py2,
    grad_colors=[(255,235,100),(255,165,20)], glow_color=(190,120,0),
    glow_radii=[(16,60),(8,110),(4,150)], anchor="mt")

# ── メダル上テキスト ──────────────────────────
mcx = medal_x + medal_size // 2
mcy = medal_y + int(medal_size * 0.50)
d4 = ImageDraw.Draw(txt)
t1 = "10大"
t2 = "特典"
tw1, th1 = text_size(t1, font_medal)
tw2, th2 = text_size(t2, font_medal)
d4.text((mcx - tw1//2, mcy - th1 - 4), t1, font=font_medal, fill=(50,25,0,255))
d4.text((mcx - tw2//2, mcy + 4), t2, font=font_medal, fill=(50,25,0,255))

# ── 最終合成 ─────────────────────────────────
bg.alpha_composite(txt)
final = bg.convert("RGB")
out_path = "/home/ubuntu/lp_banner_v3.png"
final.save(out_path, quality=97)
print(f"Done! {final.size} -> {out_path}")
