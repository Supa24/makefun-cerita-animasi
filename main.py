#!/usr/bin/env python3
"""Entry for make.fun bounty: Cerita Pendek Terbaik untuk Animasi AI.

An original Indonesian short story about Pak Wiryo, an old kite seller at
Parangtritis beach whose kites carry written apologies -- only the honest
ones can fly -- and Bimo, a boy who finally apologises to his late father
for breaking his favourite watch and lying about it. A complete story with
named characters, a concrete seaside place, visible objects (red kite,
bamboo fence, jackfruit-sap glue, the broken watch) and an ending that lands.

Writes the story (under 1000 characters) to entry.txt in the output
directory (MAKEFUN_OUTPUT_DIR, default /output).
"""

import os

STORY = (
    "Pak Wiryo menjual layang-layang di ujung Pantai Parangtritis. "
    "Bukan sembarang layang-layang: tiap kertasnya ditulis satu permintaan maaf, "
    "dan hanya yang jujur yang bisa terbang.\n\n"
    "Suatu sore, seorang anak bernama Bimo datang dengan uang receh dan kertas kusut. "
    "\"Untuk Ayah,\" katanya pelan. "
    "\"Aku pernah memecahkan jam kesayangannya, lalu berbohong.\"\n\n"
    "Pak Wiryo mengikat kertas itu pada layang-layang merah, mengoleskan lem dari getah nangka, "
    "dan menyerahkan benangnya. "
    "\"Tarik saat angin datang. Jangan dilepas sebelum hatimu ringan.\"\n\n"
    "Bimo berlari. Layang-layang itu jatuh dua kali, tersangkut di pagar bambu, "
    "lalu tiba-tiba melesat tinggi, menari di atas ombak.\n\n"
    "Dari saku celananya, Bimo mengeluarkan jam tangan ayahnya yang selama ini ia sembunyikan. "
    "Jarumnya yang patah kini berdetak pelan. Ia tersenyum. \"Maaf, Yah.\"\n\n"
    "Di belakangnya, Pak Wiryo mencatat di buku kecil: layang-layang ke-412 akhirnya terbang."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(STORY)
    except OSError:
        # Fall back to a local ./output directory if the chosen dir is not writable.
        output_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(STORY)
    print(f"Wrote {len(STORY)} characters to {path}")


if __name__ == "__main__":
    main()
