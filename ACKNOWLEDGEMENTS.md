# Acknowledgements and Prior Art

This pre-registration makes no claim of priority or original invention of its underlying building blocks. All protocols in this repository explicitly build on, credit, and test combinations of the following prior work:

1. **Mariusz Kurman (`mkurman`)** — [`mkurman/braincell-v2-2.4b-zorai`](https://huggingface.co/mkurman/braincell-v2-2.4b-zorai) (`sha=8fdbcdc890e505cdb2fe8eb3c21048cfffa1b94f`, Apache-2.0): zero-initialized `tanh`-gated progressive surgical retrofit (`start + tanh(s)*(candidate - start)`), tied low-rank correction pass with rank-64 residual readout, tiny `dim=256` routed SwiGLU micro-cells alongside shared FFN, cross-cycle depth attention, value residuals, post-compaction multi-format resumption diagnostics, and transparent public benchmark/limitation reporting.
2. **Sarthak Harne, Yash Pandya, and Akshay Nambi** (Microsoft Research) — *Off-Policy Hindsight Distillation* ([arXiv:2612.08251](https://arxiv.org/abs/2612.08251), Dec 2026): OPHD and Multi-Teacher Off-Policy Hindsight Distillation (MOPHD) using importance-weighted look-ahead hindsight supervision.
3. **Looped-LLM and Adaptive Halting Literature (2025–2026):**
   - *LoopUS: Recasting Pretrained LLMs into Looped Latent Refinement Models* (May 2026) — recasting dense LLMs into looped refinement models with early-exit confidence heads.
   - *Do Halting Heads Really Save Compute in Looped Language Models?* (Oct 2026) — empirical critique showing halting-head collapse and batch-straggler wall-clock penalties.
   - *Decoding Looped Transformers Better for (Almost) Free* (Oct 2026) — intermediate recurrent states as contrastive prediction pairs.
   - *Rectifying Latent Dynamics inside Looped Transformers* (Nov 2026) — depth stability and recursive routing (Ouro, Huginn, Mixture-of-Recursions).
4. **Multi-Chart Manifolds, Cycle Consistency, and Hodge Theory:**
   - Stefan Schonsheck, Jie Chen, and Rongjie Lai — *Chart Auto-Encoders for Manifold Structured Data* (2019) and subsequent Variational Atlas Autoencoder / multi-chart neural parameterization literature.
   - Qixing Huang and Leonidas Guibas — *Consistent Shape Maps via Semidefinite Programming* (2013) — cycle consistency (`g_CA g_BC g_AB ~ I`).
   - Xiaoye Jiang, Lek-Heng Lim, Yuan Yao, and Yinyu Ye — *Statistical Ranking and Combinatorial Hodge Theory* (*Mathematical Programming*, 2011) — HodgeRank $H^1$ curl decomposition.
5. **Symbolic Indexing, Abstention, Spectral Sufficiency, and Cross-Model / Same-Model Geometry:**
   - **Bo Dai, Na Li, and Dale Schuurmans** (STACX Lab) — [*Spectral Representation I: What Is Self-Supervised Learning Really Learning?*](https://stacx-lab.github.io/blog/what-is-ssl-learning/) (Dec 2026) and *Spectral Ghost in Representation Learning* (2026; plus Guo et al. 2026 *MINC* & Shribak et al. 2024 *Diffusion Spectral Representation*): PMI spectral decomposition $\frac{P(x,x')}{P(x)P(x')}=\langle\phi(x),\phi(x')\rangle$, parametrization-matched readout heads, shared output basis $\psi(y)$ vs prompt-conditioned $\upsilon(p,\bar x)$, unbiased $i \ne j$ pairwise U-statistic covariance penalties for any batch size $B \ge 2$, diffusion-vs-DAE noise-side mirror symmetry, and Projected Representation Learning with orthonormal fixed-target regression.
   - **Ludovico Comito** — [`ludocomito/platonic-self-refinement`](https://github.com/ludocomito/platonic-self-refinement) (`sha=59bc7469980e07569a6d5a0850a279d05e2f76a2`, MIT, Dec 14, 2026; blog `https://ludocomito.dev/blog/platonic-self-refinement/`): closed-form single-SVD `Z_0 -> Z_ICL` orthogonal Procrustes rotation patched on the final prefill token (`only_first_pass=True`), downstream MLP vs Attention readout localization (`94.31%` vs `4.95%`), and transparent public cross-dataset PopQA/TriviaQA collateral-damage reporting.
   - Lin Yutang — MingKwai Chinese Typewriter (`US Pat 2,613,795`, hard/soft key-tray decomposition).
   - Chu Bong-Foo — Cangjie input method (`X` abstention key, 1976/1982).
   - Vivien Cheng et al. (Stanford Hazy Research) — *Plato's Key* (2026) and [`Atlas3DSS/platos-key-swiglu-pullback`](https://github.com/Atlas3DSS/platos-key-swiglu-pullback) (Apache-2.0).
6. **Local-Context Conditioning, Inference Optimization, & Display Physics Analogies:**
   - **Clifford Geertz** — *Thick Description: Toward an Interpretive Theory of Culture* (*The Interpretation of Cultures*, 1973), motivating local contextual fiber conditioning $c = (t_{\text{epoch}}, g_{\text{geo}}, s_{\text{soc}})$ over thin global abstraction.
   - **Callosum Technologies Ltd.** — [*Arbor I: Specialisation*](https://www.callosum.com/blog/arbor-specialisation) (Dec 16, 2026): fixed-slot wide-tree vs deep-chain allocation on one captured verify graph, pre-verify branch pruning to minimum captured verify buckets, hardware-roofline-conditioned verify-knee policies ($T_{\text{verify}}(S)$), producer-side reshaped layer-group pipelined KV handoff, and constrained per-kW/Joule resource optimization.
   - LangChain Labs `raven-1` technical report (Dec 16, 2026) — asymmetric MoE top-$k$ prefill vs query routing and structured JSONPath evidence schemas.
   - Computational display physics — CRT multi-pass interlaced refresh, Mini-LED coarse backlight zone point-spread-function (PSF) condensation, LCD shutter gain compensation, halo/bloom suppression, and Floyd–Steinberg error diffusion.
7. **Open-Weight Base Models (Apache-2.0):**
   - Alibaba Qwen Team — Qwen3 / Qwen3.5 dense open-weight models (Apache-2.0).
   - Inkling looped-core transformer lineage (used as native looper control arm where applicable).
