import argparse
import math
import os
import sys
from datetime import datetime
from PIL import Image, ImageDraw, ImageFont

BULAN_ID = [
    "Januari", "Februari", "Maret", "April", "Mei", "Juni",
    "Juli", "Agustus", "September", "Oktober", "November", "Desember",
]


def format_tanggal_indo(dt: datetime) -> str:
    return f"{dt.day} {BULAN_ID[dt.month - 1]} {dt.year}"


def get_font(size: int):
    font_candidates = [
        # Linux / Kali / Termux (jika ada font ttf)
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
        "/system/fonts/Roboto-Bold.ttf",
        # Windows
        "C:\\Windows\\Fonts\\arialbd.ttf",
        "C:\\Windows\\Fonts\\calibrib.ttf",
        "arial.ttf",
    ]
    for path in font_candidates:
        if os.path.exists(path):
            try:
                return ImageFont.truetype(path, size)
            except Exception:
                continue

    # Fallback Pillow (bisa load_default dengan size di Pillow modern)
    try:
        return ImageFont.load_default(size=size)
    except TypeError:
        return ImageFont.load_default()


def draw_tiled_layer(
    width: int,
    height: int,
    text: str,
    font,
    color,
    angle: float,
    spacing_x: int,
    spacing_y: int,
    offset_x: int = 0,
    offset_y: int = 0,
):
    diag = int(math.hypot(width, height)) + max(spacing_x, spacing_y) * 2
    canvas = Image.new("RGBA", (diag, diag), (0, 0, 0, 0))
    draw = ImageDraw.Draw(canvas)

    row = 0
    for y in range(0, diag, spacing_y):
        shift = (spacing_x // 2) if (row % 2 == 1) else 0
        for x in range(0, diag, spacing_x):
            draw.text((x + shift + offset_x, y + offset_y), text, font=font, fill=color)
        row += 1

    rotated = canvas.rotate(angle, expand=True, resample=Image.BICUBIC)
    rw, rh = rotated.size
    left = (rw - width) // 2
    top = (rh - height) // 2
    return rotated.crop((left, top, left + width, top + height))


def stempel_ktp(
    image_path: str,
    text: str,
    output_path=None,
    angle: float = 28.0,
    opacity: int = 115,
    no_date: bool = False,
    scale: float = 1.5,
):
    clean_path = os.path.expanduser(image_path.strip().strip('"').strip("'"))
    if not os.path.exists(clean_path):
        print(f"[!] Error: File tidak ditemukan di '{clean_path}'")
        sys.exit(1)

    base_image = Image.open(clean_path).convert("RGBA")
    width, height = base_image.size

    main_text = f"{text.strip()}  •  "
    tanggal_text = f"{format_tanggal_indo(datetime.now())}   "

    # Ukuran teks diperbesar proporsional terhadap ukuran gambar
    main_size = max(26, int(min(width, height) * 0.055 * scale))
    date_size = max(20, int(main_size * 0.80))

    main_font = get_font(main_size)
    date_font = get_font(date_size)

    tmp_draw = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    m_box = tmp_draw.textbbox((0, 0), main_text, font=main_font)
    m_w = max(100, m_box[2] - m_box[0])
    m_h = max(32, m_box[3] - m_box[1])

    d_box = tmp_draw.textbbox((0, 0), tanggal_text, font=date_font)
    d_w = max(100, d_box[2] - d_box[0])
    d_h = max(28, d_box[3] - d_box[1])

    main_color = (195, 35, 35, opacity)
    date_color = (165, 25, 25, max(50, int(opacity * 0.78)))

    spacing_y = int(m_h * 3.4)

    layer_main = draw_tiled_layer(
        width=width,
        height=height,
        text=main_text,
        font=main_font,
        color=main_color,
        angle=angle,
        spacing_x=m_w + int(45 * scale),
        spacing_y=spacing_y,
    )
    combined = Image.alpha_composite(base_image, layer_main)

    if not no_date:
        layer_date = draw_tiled_layer(
            width=width,
            height=height,
            text=tanggal_text,
            font=date_font,
            color=date_color,
            angle=angle,
            spacing_x=d_w + int(55 * scale),
            spacing_y=spacing_y,
            offset_x=m_w // 3,
            offset_y=int(m_h * 1.55),
        )
        combined = Image.alpha_composite(combined, layer_date)

    if not output_path:
        directory, filename = os.path.split(clean_path)
        name, _ = os.path.splitext(filename)
        output_path = os.path.join(directory, f"{name}_stempel.png")

    combined.convert("RGB").save(output_path, quality=95)
    print(f"[+] Berhasil! Hasil disimpan di: {output_path}")


def main():
    parser = argparse.ArgumentParser(description="Tool Stempel Berulang KTP")
    parser.add_argument("-w", "--word", type=str, help="Kata-kata stempel")
    parser.add_argument("-f", "--file", type=str, help="Lokasi file foto KTP")
    parser.add_argument("-o", "--output", type=str, help="Lokasi/nama file hasil (opsional)")
    parser.add_argument("--angle", type=float, default=28.0, help="Kemiringan stempel (default: 28)")
    parser.add_argument("--opacity", type=int, default=115, help="Transparansi 0-255 (default: 115)")
    parser.add_argument("--scale", type=float, default=1.5, help="Pengali ukuran teks (default: 1.5)")
    parser.add_argument("--no-date", action="store_true", help="Matikan lapisan tanggal otomatis")

    args = parser.parse_args()

    word = args.word if args.word is not None else input("Masukkan kata-kata stempel: ").strip()
    file_path = args.file if args.file is not None else input("Masukkan lokasi file KTP: ").strip()

    if not word or not file_path:
        print("[!] Kata-kata stempel dan lokasi file tidak boleh kosong.")
        sys.exit(1)

    stempel_ktp(
        image_path=file_path,
        text=word,
        output_path=args.output,
        angle=args.angle,
        opacity=args.opacity,
        no_date=args.no_date,
        scale=args.scale,
    )


if __name__ == "__main__":
    main()