from pathlib import Path
from PIL import Image, ImageOps

SOURCE = Path("../wedding-photos-originals")
OUTPUT = Path("photos")

MAX_SIZE = 2200
JPEG_QUALITY = 82

OUTPUT.mkdir(exist_ok=True)

extensions = {".jpg", ".jpeg", ".png", ".webp"}

files = [
    file
    for file in SOURCE.rglob("*")
    if file.is_file() and file.suffix.lower() in extensions
]

print(f"Found {len(files)} images.")

for index, file in enumerate(files, start=1):

    relative_path = file.relative_to(SOURCE)

    # Preserve the original filename
    output_file = OUTPUT / relative_path

    # Website copies will be JPEGs
    output_file = output_file.with_suffix(".jpg")

    output_file.parent.mkdir(parents=True, exist_ok=True)

    try:
        with Image.open(file) as image:

            # Correct images taken in portrait orientation
            image = ImageOps.exif_transpose(image)

            if image.mode != "RGB":
                image = image.convert("RGB")

            image.thumbnail(
                (MAX_SIZE, MAX_SIZE),
                Image.Resampling.LANCZOS
            )

            image.save(
                output_file,
                "JPEG",
                quality=JPEG_QUALITY,
                optimize=True,
                progressive=True
            )

        print(
            f"[{index}/{len(files)}] "
            f"{file.name} -> {output_file.name}"
        )

    except Exception as error:
        print(f"ERROR: {file}: {error}")

print("")
print("Finished optimizing images.")