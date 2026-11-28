from PIL import Image

def make_compact_image(input_path, output_path, target_aspect=2.4):
    im = Image.open(input_path)
    w, h = im.size
    current_aspect = w / h
    
    if current_aspect < target_aspect:
        # Pad width so height scales down when fitted to page width
        new_w = int(h * target_aspect)
        new_im = Image.new("RGBA", (new_w, h), (255, 255, 255, 0))
        # Center horizontally
        offset_x = (new_w - w) // 2
        new_im.paste(im, (offset_x, 0))
        new_im.save(output_path)
        print(f"Padded {input_path} -> {output_path}: old={im.size}, new={new_im.size}")
    else:
        im.save(output_path)
        print(f"Kept {input_path} -> {output_path}: size={im.size}")

# Make compact figures
make_compact_image('c:/ttki/figures/fig0_chronological_split_flowchart.png', 'c:/ttki/figures/fig0_compact.png', target_aspect=2.3)
make_compact_image('c:/ttki/figures/fig1_eda_distribution.png', 'c:/ttki/figures/fig1_compact.png', target_aspect=2.8)
make_compact_image('c:/ttki/figures/fig3_calibration_comparison.png', 'c:/ttki/figures/fig3_compact.png', target_aspect=2.2)
