import matplotlib.pyplot as plt

def render_equation(latex_str, filename, figsize=(6, 1.1), fontsize=16):
    fig, ax = plt.subplots(figsize=figsize, dpi=300)
    ax.axis('off')
    ax.text(0.5, 0.5, latex_str, fontsize=fontsize, ha='center', va='center', color='#111827')
    plt.tight_layout()
    plt.savefig(filename, bbox_inches='tight', transparent=True)
    plt.close()
    print(f"Saved: {filename}")

# Eq 1: Platt Scaling
render_equation(
    r'$P(y=1 \mid f) = \frac{1}{1 + \exp(A \cdot f + B)}$',
    'c:/ttki/figures/eq1_platt.png',
    figsize=(5.5, 1.2),
    fontsize=16
)

# Eq 2: ECE
render_equation(
    r'$\mathrm{ECE} = \sum_{b=1}^{B} \frac{N_b}{N} \, \left| \mathrm{acc}(b) - \mathrm{conf}(b) \right|$',
    'c:/ttki/figures/eq2_ece.png',
    figsize=(6.5, 1.3),
    fontsize=16
)

# Eq 3: Recall Max
render_equation(
    r'$\mathrm{Recall}_{\max} = \frac{k}{N_{\mathrm{mangkir}}} = \frac{1.657}{2.936} \approx 56,44\%$',
    'c:/ttki/figures/eq3_recall_max.png',
    figsize=(6.0, 1.2),
    fontsize=16
)

# Eq 4: Lift
render_equation(
    r'$\mathrm{Lift} = \frac{\mathrm{Precision@10\%}}{\mathrm{Base\ Rate}} = \frac{38,02\%}{17,71\%} \approx 2,15\times$',
    'c:/ttki/figures/eq4_lift.png',
    figsize=(6.0, 1.2),
    fontsize=16
)
