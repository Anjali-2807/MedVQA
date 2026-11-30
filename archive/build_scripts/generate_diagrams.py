import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as patches

os.makedirs('figures', exist_ok=True)

def draw_overall_architecture():
    fig, ax = plt.subplots(figsize=(15, 8), dpi=300)
    ax.set_xlim(0, 15)
    ax.set_ylim(0, 8)
    ax.axis('off')

    # Background panels
    colors = {
        'fcfa': '#EBF5FB',
        'kge': '#E8F8F5',
        'cmir': '#FEF9E7',
        'famt': '#FDEDEC'
    }

    # Module A: FCFA
    rect_a = patches.FancyBboxPatch((0.2, 0.4), 3.4, 7.2, boxstyle="round,pad=0.1", ec="#2980B9", fc=colors['fcfa'], lw=1.5)
    ax.add_patch(rect_a)
    ax.text(1.9, 7.3, "(a) Fine-Grained Cross-Modal\nFeature Alignment (FCFA)", ha='center', va='center', weight='bold', fontsize=10, color="#1B4F72")

    ax.add_patch(patches.FancyBboxPatch((0.5, 5.8), 2.8, 0.9, boxstyle="round,pad=0.05", ec="#3498DB", fc="#AED6F1"))
    ax.text(1.9, 6.25, "Vision Encoder (ViT-B/16)\nInput Medical Image (v)", ha='center', va='center', fontsize=8.5)

    ax.add_patch(patches.FancyBboxPatch((0.5, 4.4), 2.8, 0.9, boxstyle="round,pad=0.05", ec="#3498DB", fc="#AED6F1"))
    ax.text(1.9, 4.85, "Text Encoder (RoBERTa)\nClinical Question (q)", ha='center', va='center', fontsize=8.5)

    ax.add_patch(patches.FancyBboxPatch((0.5, 2.2), 2.8, 1.8, boxstyle="round,pad=0.05", ec="#1B4F72", fc="#D4E6F1"))
    ax.text(1.9, 3.6, "Question-Aware Q-Former", ha='center', va='center', weight='bold', fontsize=9)
    ax.text(1.9, 3.1, "• Self-Attention (Queries)\n• Cross-Attention (Visual v)\n• GELU 2-layer FFN", ha='center', va='center', fontsize=7.5)
    ax.text(1.9, 2.5, "Learnable Queries: z in R^{32 x 768}", ha='center', va='center', fontsize=7.5, style='italic')

    ax.add_patch(patches.FancyBboxPatch((0.7, 0.7), 2.4, 0.8, boxstyle="round,pad=0.05", ec="#E74C3C", fc="#FADBD8"))
    ax.text(1.9, 1.1, "Bidirectional CMCL Loss\nL_vtc = 0.5*(L_v2t + L_t2v)", ha='center', va='center', weight='bold', fontsize=8, color="#922B21")

    # Arrows in Module A
    ax.annotate('', xy=(1.9, 4.0), xytext=(1.9, 4.4), arrowprops=dict(arrowstyle="->", lw=1.2, color="#2C3E50"))
    ax.annotate('', xy=(1.9, 4.0), xytext=(1.9, 5.8), arrowprops=dict(arrowstyle="->", lw=1.2, color="#2C3E50"))
    ax.annotate('', xy=(1.9, 1.5), xytext=(1.9, 2.2), arrowprops=dict(arrowstyle="->", lw=1.2, color="#E74C3C"))

    # Module B: KGE
    rect_b = patches.FancyBboxPatch((3.8, 0.4), 3.4, 7.2, boxstyle="round,pad=0.1", ec="#16A085", fc=colors['kge'], lw=1.5)
    ax.add_patch(rect_b)
    ax.text(5.5, 7.3, "(b) Knowledge Graph\nEmbedding (KGE)", ha='center', va='center', weight='bold', fontsize=10, color="#0E6251")

    ax.add_patch(patches.FancyBboxPatch((4.1, 5.5), 2.8, 1.2, boxstyle="round,pad=0.05", ec="#1ABC9C", fc="#A3E4D7"))
    ax.text(5.5, 6.1, "Medical Knowledge Graph (k)\nSLAKE 577 Nodes (Organs, Diseases)\nAdjacency Matrix M_adj", ha='center', va='center', fontsize=8)

    ax.add_patch(patches.FancyBboxPatch((4.1, 3.8), 2.8, 1.1, boxstyle="round,pad=0.05", ec="#16A085", fc="#A2D9CE"))
    ax.text(5.5, 4.35, "Graph Attention Network (GAT)\nf_g = GAT(f_od, M_adj)\nGlobal Relational Encoding", ha='center', va='center', weight='bold', fontsize=8.5)

    ax.add_patch(patches.FancyBboxPatch((4.1, 2.1), 2.8, 1.1, boxstyle="round,pad=0.05", ec="#117A65", fc="#A2D9CE"))
    ax.text(5.5, 2.65, "Question-Guided Cross-Attention\nQuery: f_g | Key/Val: Question (t)\nk' = Softmax(f_g W_Q t W_K / sqrt(d)) t W_V", ha='center', va='center', fontsize=7.5)

    ax.add_patch(patches.FancyBboxPatch((4.1, 0.7), 2.8, 0.9, boxstyle="round,pad=0.05", ec="#16A085", fc="#D1F2EB"))
    ax.text(5.5, 1.15, "1D Conv Organ Projection\nConv1d(577 -> 32) -> k''", ha='center', va='center', fontsize=8)

    # Arrows in Module B
    ax.annotate('', xy=(5.5, 4.9), xytext=(5.5, 5.5), arrowprops=dict(arrowstyle="->", lw=1.2, color="#2C3E50"))
    ax.annotate('', xy=(5.5, 3.2), xytext=(5.5, 3.8), arrowprops=dict(arrowstyle="->", lw=1.2, color="#2C3E50"))
    ax.annotate('', xy=(5.5, 1.6), xytext=(5.5, 2.1), arrowprops=dict(arrowstyle="->", lw=1.2, color="#2C3E50"))

    # Module C: CMIR (Our Custom Bi-LR-CMM)
    rect_c = patches.FancyBboxPatch((7.4, 0.4), 4.2, 7.2, boxstyle="round,pad=0.1", ec="#F39C12", fc=colors['cmir'], lw=2.0)
    ax.add_patch(rect_c)
    ax.text(9.5, 7.3, "(c) Cross-Modal Interaction (CMIR)\n[OUR ENHANCED BI-LR-CMM]", ha='center', va='center', weight='bold', fontsize=10, color="#7E5109")

    ax.add_patch(patches.FancyBboxPatch((7.7, 5.0), 3.6, 1.7, boxstyle="round,pad=0.05", ec="#E67E22", fc="#FDEBD0"))
    ax.text(9.5, 6.35, "Bidirectional Low-Rank CMM\n(Visual Queries z' <-> Text t')", ha='center', va='center', weight='bold', fontsize=8.5)
    ax.text(9.5, 5.65, "• LowRankCrossAlign (rank r=64)\n• Affine FiLM Modulation (gamma, beta)\n• Gated Bidirectional SSM Scan (w*Fwd + (1-w)*Bwd)\n• Cross-Gating SiLU(z_v) * sig(z_q)", ha='center', va='center', fontsize=7.2)

    ax.add_patch(patches.FancyBboxPatch((7.7, 3.0), 3.6, 1.7, boxstyle="round,pad=0.05", ec="#E67E22", fc="#FDEBD0"))
    ax.text(9.5, 4.35, "Bidirectional Low-Rank CMM\n(Knowledge Graph k'' <-> Text t')", ha='center', va='center', weight='bold', fontsize=8.5)
    ax.text(9.5, 3.65, "• Rank-64 KG Alignment\n• Modulated State-Space Scans\n• Linear Complexity O(L*d + L*r)", ha='center', va='center', fontsize=7.2)

    ax.add_patch(patches.FancyBboxPatch((7.7, 0.7), 3.6, 1.8, boxstyle="round,pad=0.05", ec="#D35400", fc="#EDBB99"))
    ax.text(9.5, 2.1, "Adaptive KG Fusion (AdaptiveKGFusion)", ha='center', va='center', weight='bold', fontsize=8.5)
    ax.text(9.5, 1.45, "Dynamic Gates:\neta = sig(W_eta [t_z2t, t_k2t])\ntheta = sig(W_theta [t_z2t, k_aligned])\nSummary Feedback: z + tanh(gate)*z_global", ha='center', va='center', fontsize=7.2)

    # Connections into Module C
    ax.annotate('', xy=(7.7, 5.8), xytext=(3.3, 2.5), arrowprops=dict(arrowstyle="->", lw=1.5, color="#2980B9"))
    ax.annotate('', xy=(7.7, 3.8), xytext=(6.9, 1.15), arrowprops=dict(arrowstyle="->", lw=1.5, color="#16A085"))
    ax.annotate('', xy=(9.5, 2.5), xytext=(9.5, 3.0), arrowprops=dict(arrowstyle="->", lw=1.2, color="#D35400"))
    ax.annotate('', xy=(9.5, 2.5), xytext=(9.5, 5.0), arrowprops=dict(arrowstyle="->", lw=1.2, color="#D35400"))

    # Module D: FAMT
    rect_d = patches.FancyBboxPatch((11.8, 0.4), 3.0, 7.2, boxstyle="round,pad=0.1", ec="#C0392B", fc=colors['famt'], lw=1.5)
    ax.add_patch(rect_d)
    ax.text(13.3, 7.3, "(d) Multi-Task Learning\n(FAMT)", ha='center', va='center', weight='bold', fontsize=10, color="#78281F")

    ax.add_patch(patches.FancyBboxPatch((12.1, 4.3), 2.4, 2.2, boxstyle="round,pad=0.05", ec="#C0392B", fc="#F5B7B1"))
    ax.text(13.3, 6.0, "Classification Head\n(Used for Inference)", ha='center', va='center', weight='bold', fontsize=8.5)
    ax.text(13.3, 5.1, "• Linear -> Norm -> GELU -> Linear\n• Predicts answer a_hat in A\n• Cross-Entropy Loss L_cls", ha='center', va='center', fontsize=7.5)
    ax.text(13.3, 4.5, "Diagnostic Answer Output", ha='center', va='center', weight='bold', fontsize=8, color="#922B21")

    ax.add_patch(patches.FancyBboxPatch((12.1, 1.2), 2.4, 2.4, boxstyle="round,pad=0.05", ec="#8E44AD", fc="#D7BDE2"))
    ax.text(13.3, 3.1, "Auxiliary Head (AHead)\n(Training Only)", ha='center', va='center', weight='bold', fontsize=8.5, color="#4A235A")
    ax.text(13.3, 2.1, "• Fine-Tuned T5 Decoder\n• Learnable Mask M\n• Generates free-form answers\n• Auxiliary Loss L_aux", ha='center', va='center', fontsize=7.5)

    # Connections into Module D
    ax.annotate('', xy=(12.1, 5.4), xytext=(11.3, 1.6), arrowprops=dict(arrowstyle="->", lw=1.5, color="#C0392B"))
    ax.annotate('', xy=(12.1, 2.4), xytext=(11.3, 1.6), arrowprops=dict(arrowstyle="->", lw=1.5, color="#8E44AD"))

    fig.suptitle("FIGURE 1: Complete KG-CMI Framework with Proposed Bidirectional Low-Rank Modulated Cross-Mamba (Bi-LR-CMM)", fontsize=12, weight='bold', y=0.98)
    plt.tight_layout()
    fig.savefig('figures/fig1_overall_architecture.png', bbox_inches='tight')
    plt.close(fig)
    print("✓ Successfully generated figures/fig1_overall_architecture.png")

def draw_modified_cross_mamba():
    fig, ax = plt.subplots(figsize=(14, 9), dpi=300)
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 9)
    ax.axis('off')

    # Border
    rect_main = patches.FancyBboxPatch((0.4, 0.4), 13.2, 8.2, boxstyle="round,pad=0.1", ec="#2C3E50", fc="#F8F9F9", lw=2)
    ax.add_patch(rect_main)

    ax.text(7.0, 8.2, "FIGURE 2: DETAILED ARCHITECTURE OF CUSTOMIZED CROSS-MODAL MAMBA (Bi-LR-CMM) BLOCK", ha='center', va='center', weight='bold', fontsize=11, color="#1A5276")

    # Inputs
    ax.add_patch(patches.FancyBboxPatch((1.2, 7.0), 3.4, 0.7, boxstyle="round,pad=0.05", ec="#2980B9", fc="#D4E6F1"))
    ax.text(2.9, 7.35, "Visual Queries: x_v in R^{B x 32 x 768}", ha='center', va='center', weight='bold', fontsize=8.5)

    ax.add_patch(patches.FancyBboxPatch((9.4, 7.0), 3.4, 0.7, boxstyle="round,pad=0.05", ec="#27AE60", fc="#D5F5E3"))
    ax.text(11.1, 7.35, "Question Tokens: x_q in R^{B x L_q x 768}", ha='center', va='center', weight='bold', fontsize=8.5)

    # 1. LowRankCrossAlign
    rect_align = patches.FancyBboxPatch((3.5, 5.7), 7.0, 1.0, boxstyle="round,pad=0.08", ec="#8E44AD", fc="#F4ECF7", lw=1.5)
    ax.add_patch(rect_align)
    ax.text(7.0, 6.35, "LowRankCrossAlign (Rank r = 64 Linear Projection Alignment)", ha='center', va='center', weight='bold', fontsize=9.5, color="#512E5F")
    ax.text(7.0, 5.95, "Q = X_tgt W_Q, K = X_src W_K | Attn = Softmax(Q K^T / sqrt(64)) | Params: 98K (95.8% reduction)", ha='center', va='center', fontsize=8)

    ax.annotate('', xy=(4.8, 6.7), xytext=(2.9, 7.0), arrowprops=dict(arrowstyle="->", lw=1.3, color="#2980B9"))
    ax.annotate('', xy=(9.2, 6.7), xytext=(11.1, 7.0), arrowprops=dict(arrowstyle="->", lw=1.3, color="#27AE60"))

    # Cross arrows
    ax.text(2.6, 5.2, "q_for_v in R^{B x 32 x 768}", ha='center', va='center', fontsize=7.5, color="#8E44AD")
    ax.text(11.4, 5.2, "v_for_q in R^{B x L_q x 768}", ha='center', va='center', fontsize=7.5, color="#8E44AD")
    ax.annotate('', xy=(2.6, 4.8), xytext=(4.5, 5.7), arrowprops=dict(arrowstyle="->", lw=1.2, color="#8E44AD"))
    ax.annotate('', xy=(11.4, 4.8), xytext=(9.5, 5.7), arrowprops=dict(arrowstyle="->", lw=1.2, color="#8E44AD"))

    # 2. FiLM Modulation
    ax.add_patch(patches.FancyBboxPatch((1.0, 3.8), 3.2, 1.0, boxstyle="round,pad=0.05", ec="#E67E22", fc="#FDEBD0"))
    ax.text(2.6, 4.4, "Affine FiLM Modulation (mod_v)", ha='center', va='center', weight='bold', fontsize=8)
    ax.text(2.6, 4.0, "x_v_mod = x_v*(1 + tanh(gamma_v)) + beta_v", ha='center', va='center', fontsize=7.2)

    ax.add_patch(patches.FancyBboxPatch((9.8, 3.8), 3.2, 1.0, boxstyle="round,pad=0.05", ec="#E67E22", fc="#FDEBD0"))
    ax.text(11.4, 4.4, "Affine FiLM Modulation (mod_q)", ha='center', va='center', weight='bold', fontsize=8)
    ax.text(11.4, 4.0, "x_q_mod = x_q*(1 + tanh(gamma_q)) + beta_q", ha='center', va='center', fontsize=7.2)

    # 3. Gated Bidirectional Selective Scan
    rect_ssm_v = patches.FancyBboxPatch((0.8, 2.0), 3.6, 1.5, boxstyle="round,pad=0.05", ec="#C0392B", fc="#FDEDEC", lw=1.5)
    ax.add_patch(rect_ssm_v)
    ax.text(2.6, 3.15, "Gated Bidirectional Scan (Visual)", ha='center', va='center', weight='bold', fontsize=8.5, color="#922B21")
    ax.text(2.6, 2.7, "Forward SSM: y_fwd = SSM(x_fwd)\nBackward SSM: y_bwd = Flip(SSM(Flip(x)))\nw_v = sig(bi_gate_v) | y_v = w_v*y_fwd + (1-w_v)*y_bwd", ha='center', va='center', fontsize=7)

    rect_ssm_q = patches.FancyBboxPatch((9.6, 2.0), 3.6, 1.5, boxstyle="round,pad=0.05", ec="#C0392B", fc="#FDEDEC", lw=1.5)
    ax.add_patch(rect_ssm_q)
    ax.text(11.4, 3.15, "Gated Bidirectional Scan (Text)", ha='center', va='center', weight='bold', fontsize=8.5, color="#922B21")
    ax.text(11.4, 2.7, "Forward SSM: y_fwd = SSM(x_fwd)\nBackward SSM: y_bwd = Flip(SSM(Flip(x)))\nw_q = sig(bi_gate_q) | y_q = w_q*y_fwd + (1-w_q)*y_bwd", ha='center', va='center', fontsize=7)

    ax.annotate('', xy=(2.6, 3.5), xytext=(2.6, 3.8), arrowprops=dict(arrowstyle="->", lw=1.2, color="#2C3E50"))
    ax.annotate('', xy=(11.4, 3.5), xytext=(11.4, 3.8), arrowprops=dict(arrowstyle="->", lw=1.2, color="#2C3E50"))

    # 4. Cross Gating
    rect_gate = patches.FancyBboxPatch((4.8, 1.8), 4.4, 1.4, boxstyle="round,pad=0.05", ec="#2980B9", fc="#EBF5FB", lw=1.2)
    ax.add_patch(rect_gate)
    ax.text(7.0, 2.8, "Cross-Modal Gating Branch", ha='center', va='center', weight='bold', fontsize=8.5, color="#1B4F72")
    ax.text(7.0, 2.3, "AdaptiveAvgPool1d across lengths\nqv_v = SiLU(z_v) * sigmoid(z_q_aligned)\nqv_q = SiLU(z_q) * sigmoid(z_v_aligned)", ha='center', va='center', fontsize=7.2)

    ax.annotate('', xy=(4.8, 2.5), xytext=(4.4, 2.5), arrowprops=dict(arrowstyle="<->", lw=1.2, color="#2980B9"))
    ax.annotate('', xy=(9.2, 2.5), xytext=(9.6, 2.5), arrowprops=dict(arrowstyle="<->", lw=1.2, color="#2980B9"))

    # 5. Output Projections & Residuals
    ax.add_patch(patches.FancyBboxPatch((1.2, 0.6), 2.8, 0.9, boxstyle="round,pad=0.05", ec="#1B4F72", fc="#AED6F1"))
    ax.text(2.6, 1.05, "Linear Out + Residual\nout_v = W_out(y_v * qv_v) + x_v", ha='center', va='center', weight='bold', fontsize=7.5)

    ax.add_patch(patches.FancyBboxPatch((10.0, 0.6), 2.8, 0.9, boxstyle="round,pad=0.05", ec="#1B4F72", fc="#AED6F1"))
    ax.text(11.4, 1.05, "Linear Out + Residual\nout_q = W_out(y_q * qv_q) + x_q", ha='center', va='center', weight='bold', fontsize=7.5)

    ax.annotate('', xy=(2.6, 1.5), xytext=(2.6, 2.0), arrowprops=dict(arrowstyle="->", lw=1.2, color="#2C3E50"))
    ax.annotate('', xy=(11.4, 1.5), xytext=(11.4, 2.0), arrowprops=dict(arrowstyle="->", lw=1.2, color="#2C3E50"))

    plt.tight_layout()
    fig.savefig('figures/fig2_modified_cross_mamba.png', bbox_inches='tight')
    plt.close(fig)
    print("✓ Successfully generated figures/fig2_modified_cross_mamba.png")

def draw_adaptive_kg_fusion():
    fig, ax = plt.subplots(figsize=(12, 7), dpi=300)
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 7)
    ax.axis('off')

    rect_main = patches.FancyBboxPatch((0.4, 0.4), 11.2, 6.2, boxstyle="round,pad=0.1", ec="#D35400", fc="#FEF9E7", lw=2)
    ax.add_patch(rect_main)

    ax.text(6.0, 6.2, "FIGURE 3: ADAPTIVE KNOWLEDGE GRAPH FUSION (AdaptiveKGFusion)", ha='center', va='center', weight='bold', fontsize=11, color="#7E5109")

    # Inputs
    ax.add_patch(patches.FancyBboxPatch((0.8, 4.8), 2.8, 0.8, boxstyle="round,pad=0.05", ec="#2980B9", fc="#D4E6F1"))
    ax.text(2.2, 5.2, "Primary Text Stream\nt^{z2t} (Vision-Fused Text)", ha='center', va='center', weight='bold', fontsize=8)

    ax.add_patch(patches.FancyBboxPatch((4.6, 4.8), 2.8, 0.8, boxstyle="round,pad=0.05", ec="#16A085", fc="#D1F2EB"))
    ax.text(6.0, 5.2, "Graph-Text Stream\nt^{k2t} (KG-Fused Text)", ha='center', va='center', weight='bold', fontsize=8)

    ax.add_patch(patches.FancyBboxPatch((8.4, 4.8), 2.8, 0.8, boxstyle="round,pad=0.05", ec="#8E44AD", fc="#E8DAEF"))
    ax.text(9.8, 5.2, "Knowledge Features\nk^{t2k} (KG Embeddings)", ha='center', va='center', weight='bold', fontsize=8)

    # Dynamic Gating Blocks
    ax.add_patch(patches.FancyBboxPatch((3.0, 3.2), 3.0, 1.0, boxstyle="round,pad=0.05", ec="#E67E22", fc="#FDEBD0"))
    ax.text(4.5, 3.8, "Dynamic eta Gate (eta_gate)", ha='center', va='center', weight='bold', fontsize=8)
    ax.text(4.5, 3.45, "eta = sigmoid(W_eta [t^{z2t}, t^{k2t}])\nInitial bias: -2.1972 -> sig = 0.10", ha='center', va='center', fontsize=7.2)

    ax.add_patch(patches.FancyBboxPatch((6.8, 3.2), 3.0, 1.0, boxstyle="round,pad=0.05", ec="#E67E22", fc="#FDEBD0"))
    ax.text(8.3, 3.8, "Dynamic theta Gate (theta_gate)", ha='center', va='center', weight='bold', fontsize=8)
    ax.text(8.3, 3.45, "theta = sigmoid(W_theta [t^{z2t}, k_aligned])\nInitial bias: -2.1972 -> sig = 0.10", ha='center', va='center', fontsize=7.2)

    # Sum & Norm
    ax.add_patch(patches.FancyBboxPatch((3.5, 1.6), 5.0, 1.1, boxstyle="round,pad=0.05", ec="#D35400", fc="#EDBB99"))
    ax.text(6.0, 2.3, "Dynamic Weighted Summation & LayerNorm", ha='center', va='center', weight='bold', fontsize=8.5)
    ax.text(6.0, 1.85, "fused_text = LayerNorm( t^{z2t} + eta * t^{k2t} + theta * k_aligned )\nSelf-adapting clinical prior integration", ha='center', va='center', fontsize=7.5)

    # Visual Summary Feedback
    ax.add_patch(patches.FancyBboxPatch((1.0, 0.8), 10.0, 0.6, boxstyle="round,pad=0.05", ec="#1B4F72", fc="#AED6F1"))
    ax.text(6.0, 1.1, "Visual Summary Context Gate: z^{t2z} = z^{t2z} + tanh(vis_summary_gate) * mean(z^{t2z})", ha='center', va='center', weight='bold', fontsize=8)

    plt.tight_layout()
    fig.savefig('figures/fig3_adaptive_kg_fusion.png', bbox_inches='tight')
    plt.close(fig)
    print("✓ Successfully generated figures/fig3_adaptive_kg_fusion.png")

if __name__ == '__main__':
    draw_overall_architecture()
    draw_modified_cross_mamba()
    draw_adaptive_kg_fusion()
