import matplotlib.pyplot as plt
import matplotlib.patches as patches

# Set up figure
fig, ax = plt.subplots(figsize=(14, 9), dpi=300)
ax.set_xlim(0, 14)
ax.set_ylim(0, 9)
ax.axis('off')

# Font styling
font_title = {'fontsize': 11, 'fontweight': 'bold', 'color': '#111827', 'family': 'sans-serif'}
font_header_white = {'fontsize': 11, 'fontweight': 'bold', 'color': '#FFFFFF', 'family': 'sans-serif'}
font_sub = {'fontsize': 9.5, 'color': '#374151', 'family': 'sans-serif'}
font_sub_bold = {'fontsize': 9.5, 'fontweight': 'bold', 'color': '#111827', 'family': 'sans-serif'}
font_badge = {'fontsize': 8.5, 'color': '#4B5563', 'style': 'italic', 'family': 'sans-serif'}
font_arrow = {'fontsize': 8.5, 'fontweight': 'bold', 'color': '#4B5563', 'family': 'sans-serif'}

def draw_box(x, y, w, h, bg_color, border_color, border_width=1.5, radius=0.25):
    rect = patches.FancyBboxPatch(
        (x, y), w, h,
        boxstyle=f"round,pad={radius},rounding_size={radius}",
        facecolor=bg_color,
        edgecolor=border_color,
        linewidth=border_width
    )
    ax.add_patch(rect)

def draw_arrow(x1, y1, x2, y2, color='#4B5563', text='', text_offset=(0, 0)):
    arrow = patches.FancyArrowPatch(
        (x1, y1), (x2, y2),
        arrowstyle='-|>',
        mutation_scale=15,
        linewidth=1.8,
        color=color
    )
    ax.add_patch(arrow)
    if text:
        ax.text((x1 + x2)/2 + text_offset[0], (y1 + y2)/2 + text_offset[1],
                text, ha='center', va='center', **font_arrow,
                bbox=dict(boxstyle='round,pad=0.2', facecolor='#FFFFFF', edgecolor='#E5E7EB', linewidth=1))

# 1. RAW DATASET BOX
draw_box(4.5, 7.8, 5.0, 0.8, '#F8FAFC', '#94A3B8')
ax.text(7.0, 8.35, "Raw Dataset (Kaggle No-Shows)", ha='center', va='center', **font_title)
ax.text(7.0, 8.0, "110.527 observasi pendaftaran janji temu", ha='center', va='center', **font_sub)

# Arrow 1: Audit & Cleaning
draw_arrow(7.0, 7.6, 7.0, 6.7, text="Audit & Cleaning Domain: Eliminasi Age < 0 (-1) & lead_time < 0 (-5 baris)")

# 2. CLEANED DATASET BOX
draw_box(4.5, 5.6, 5.0, 0.8, '#F0FDF4', '#16A34A')
ax.text(7.0, 6.15, "Dataset Bersih Terverifikasi (N = 110.521)", ha='center', va='center',
        fontdict={'fontsize': 11, 'fontweight': 'bold', 'color': '#166534', 'family': 'sans-serif'})
ax.text(7.0, 5.8, "Eliminasi atribut PatientId & AppointmentID (mencegah identity leakage)", ha='center', va='center',
        fontdict={'fontsize': 9.2, 'color': '#15803D', 'family': 'sans-serif'})

# Arrow 2: Sorting Temporal
draw_arrow(7.0, 5.4, 7.0, 4.4, text="Pengurutan Temporal: AppointmentDay → ScheduledDay → AppointmentID")

# Main Split Container
draw_box(0.5, 0.6, 13.0, 3.5, '#F8FAFC', '#CBD5E1', border_width=1.5, radius=0.3)
ax.text(7.0, 3.85, "PROTOKOL PEMISAHAN KRONOLOGIS BEBAS KEBOCORAN DATA (CHRONOLOGICAL SPLIT)",
        ha='center', va='center', fontdict={'fontsize': 10.5, 'fontweight': 'bold', 'color': '#1E293B', 'family': 'sans-serif'})

# Sub-box 1: TRAIN SET
draw_box(0.9, 1.6, 3.8, 1.9, '#EFF6FF', '#2563EB', border_width=1.8)
# Header badge
train_hdr = patches.FancyBboxPatch((0.9, 3.1), 3.8, 0.4, boxstyle="round,pad=0.05,rounding_size=0.1", facecolor='#2563EB', edgecolor='none')
ax.add_patch(train_hdr)
ax.text(2.8, 3.3, "TRAINING SET (70%)", ha='center', va='center', **font_header_white)
ax.text(2.8, 2.8, "77.364 Observasi (29 Apr – 30 Mei 2016)", ha='center', va='center', **font_sub_bold)
ax.text(2.8, 2.5, "Laju Mangkir (No-Show): 21,22%", ha='center', va='center', **font_sub)
ax.text(2.8, 2.1, "Peran / Alur Komputasi:", ha='center', va='center', fontdict={'fontsize': 9, 'fontweight': 'bold', 'color': '#1E40AF', 'family': 'sans-serif'})
ax.text(2.8, 1.8, "• Fit Preprocessor (Scaler & OneHotEncoder)\n• Latih Model Dasar (LR & Random Forest)", ha='center', va='center', fontdict={'fontsize': 8.5, 'color': '#1E40AF', 'family': 'sans-serif'})

# Sub-box 2: VAL SET
draw_box(5.1, 1.6, 3.8, 1.9, '#FFFBEB', '#D97706', border_width=1.8)
# Header badge
val_hdr = patches.FancyBboxPatch((5.1, 3.1), 3.8, 0.4, boxstyle="round,pad=0.05,rounding_size=0.1", facecolor='#D97706', edgecolor='none')
ax.add_patch(val_hdr)
ax.text(7.0, 3.3, "VALIDATION SET (15%)", ha='center', va='center', **font_header_white)
ax.text(7.0, 2.8, "16.578 Observasi (30 Mei – 3 Jun 2016)", ha='center', va='center', **font_sub_bold)
ax.text(7.0, 2.5, "Laju Mangkir (No-Show): 17,85%", ha='center', va='center', **font_sub)
ax.text(7.0, 2.1, "Peran / Alur Komputasi:", ha='center', va='center', fontdict={'fontsize': 9, 'fontweight': 'bold', 'color': '#B45309', 'family': 'sans-serif'})
ax.text(7.0, 1.8, "• Optimasi Decision Threshold (Skenario A)\n• Fit Kalibrasi Platt & Isotonic (Skenario B)", ha='center', va='center', fontdict={'fontsize': 8.5, 'color': '#B45309', 'family': 'sans-serif'})

# Sub-box 3: TEST SET
draw_box(9.3, 1.6, 3.8, 1.9, '#ECFDF5', '#059669', border_width=1.8)
# Header badge
test_hdr = patches.FancyBboxPatch((9.3, 3.1), 3.8, 0.4, boxstyle="round,pad=0.05,rounding_size=0.1", facecolor='#059669', edgecolor='none')
ax.add_patch(test_hdr)
ax.text(11.2, 3.3, "TEST SET (15% - UNSEEN FUTURE)", ha='center', va='center', **font_header_white)
ax.text(11.2, 2.8, "16.579 Observasi (3 Jun – 8 Jun 2016)", ha='center', va='center', **font_sub_bold)
ax.text(11.2, 2.5, "Laju Mangkir: 17,71% (2.936 Kasus Aktual)", ha='center', va='center', **font_sub)
ax.text(11.2, 2.1, "Peran / Alur Komputasi:", ha='center', va='center', fontdict={'fontsize': 9, 'fontweight': 'bold', 'color': '#047857', 'family': 'sans-serif'})
ax.text(11.2, 1.8, "• Evaluasi Murni Bebas Bocor (*Unbiased*)\n• Simulasi Kuota 10% Staf & Metrik Akhir", ha='center', va='center', fontdict={'fontsize': 8.5, 'color': '#047857', 'family': 'sans-serif'})

# Horizontal timeline line under boxes
ax.plot([1.2, 12.8], [1.3, 1.3], color='#94A3B8', linestyle='--', linewidth=1.2)
ax.text(1.2, 1.05, "29 April 2016 (Awal)", ha='left', va='center', **font_badge)
ax.text(7.0, 1.05, "Timeline Kunjungan Pasien (Urut Kronologis)", ha='center', va='center', fontdict={'fontsize': 9, 'fontweight': 'bold', 'color': '#64748B', 'family': 'sans-serif'})
ax.text(12.8, 1.05, "8 Juni 2016 (Akhir)", ha='right', va='center', **font_badge)

# Bottom Guarantee Banner
draw_box(0.5, 0.1, 13.0, 0.4, '#F1F5F9', '#94A3B8', border_width=1.0, radius=0.15)
ax.text(7.0, 0.3, "Integritas Ilmiah: Seluruh proses scaling & pelatihan diisolasi ketat pada Train/Val. Test set tidak pernah tersentuh model sebelum evaluasi akhir.",
        ha='center', va='center', fontdict={'fontsize': 8.5, 'fontstyle': 'italic', 'color': '#334155', 'family': 'sans-serif'})

plt.tight_layout()
output_path = 'c:/ttki/figures/fig0_chronological_split_flowchart.png'
plt.savefig(output_path, dpi=300, bbox_inches='tight')
plt.close()
print(f"Flowchart successfully saved to {output_path}")
