# Atlas Cartography Engine: Formal Mathematical Specification

```text
AUDIENCE: AGENTS_AND_CENTAURS_ONLY (NOT_FOR_HUMANS)
STATUS: PREREGISTERED_UNRUN (empirical_runs_executed = 0)
CLAIMS_PRIORITY_OR_FIRST: false
CLAIMS_IMPLEMENTATION_COMPLETE: false
CERTIFIES_ZERO_UNKNOWNS: false
INTERPRETIVE_SEMANTICS: NONE (formal objects, operators, invariants, and conditional hypotheses only)
```

## 0. Prior Art and Credits (Always First)

All mathematical primitives below extend or test published prior work:
- **Vivien Cheng, Jerry Liu, Morris Yau, Chris Ré** (*Plato's Key*, Stanford Hazy Research, 2026-11-25; *MLPs are Hebbians*, 2026-07-22); **Bo Dai, Na Li, Dale Schuurmans** (STACX Lab, *Spectral Ghost in Representation Learning*, Dec 2026); **Ludovico Comito** (`ludocomito/platonic-self-refinement`, `sha=59bc7469`, MIT, Dec 14, 2026); `areu01or00/qwen-tts-neuron-mapping` (2026); **Mark Y. Liberman & Lynn A. Streeter** (1978); **Amil Dravid et al.** (Rosetta Neurons, ICCV 2023 / NeurIPS 2026); `Atlas3DSS/platos-key-swiglu-pullback` (Apache-2.0); `Atlas3D/platos-flashlight-speech-stage0-keys` (Apache-2.0).
- **Mariusz Kurman** (`mkurman/braincell-v2-2.4b-zorai`, `sha=8fdbcdc890e505cdb2fe8eb3c21048cfffa1b94f`, Apache-2.0).
- **Sarthak Harne, Yash Pandya, Akshay Nambi** (*Off-Policy Hindsight Distillation*, `arXiv:2612.08251`, Dec 2026).
- **Looped-LLM & halting literature:** *LoopUS* (May 2026), *Do Halting Heads Really Save Compute in Looped Language Models?* (Oct 2026), *Decoding Looped Transformers Better for (Almost) Free* (Oct 2026), *Rectifying Latent Dynamics inside Looped Transformers* (Nov 2026).
- **Multi-chart manifolds, geodesy, cartography, tearing, cycle consistency, and Hodge/sheaf theory (1877–2019):** **F. G. Frobenius** (1877, involutivity $[X,Y]\in\mathcal{D}$); **E. Hering** (1878/1885); **F. R. Helmert** (1880, Helmert blocking); **N. A. Tissot** (1881, Tissot's indicatrix Jacobian SVD); **H. Poincaré** (1895, *Analysis Situs* / Poincaré–Hopf); **É. Cartan** (1910–1926, moving frames); **M. Morse** (1925, Morse–Smale complexes); **G. Kron** (1939–1953) & **J. P. Roth** (1955, Diakoptics); **B. Eckmann** (1944, combinatorial Hodge Laplacian); **D. Brown** (1958, bundle adjustment); **G. Wahba** (1965) / **W. Kabsch** (1976); **E. Land & J. McCann** (1971, Retinex Poisson PDE); **F. Takens** (1981); **A. Singer & H.-T. Wu** (2012); **J. Hansen & R. Ghrist** (2019, Cellular Sheaf Laplacians); **S. Schonsheck, J. Chen, R. Lai** (2019); **Q. Huang & L. Guibas** (2013); **X. Jiang et al.** (2011).
- **Key partitioning, abstention, local-context conditioning, inference specialisation, alternative silicon targets, display optics, asymmetric MoE:** **Lin Yutang** (`US Pat 2,613,795`); **Chu Bong-Foo** (Cangjie `X`, 1976/1982); **Clifford Geertz** (*Thick Description*, 1973); **Callosum Technologies Ltd.** (*Arbor I: Specialisation*, Dec 16, 2026); **`alesha-pro`** (`weird-silicon`, `sha=063d4e43`, MIT, Dec 16, 2026; **F. Petersen et al.**, NeurIPS 2022 `difflogic`); computational display local-dimming PSF / LCD shutter compensation physics; LangChain Labs `raven-1` technical report (Dec 16, 2026).
- **Open-weight hosts:** Alibaba Qwen Team (`Qwen3` / `Qwen3.5` dense, Apache-2.0); Inkling native looped-core architecture.

---

## 0.1 Core Mathematical Thesis & Falsifiable Core Hypothesis (`S = 0`)

- **Core Thesis:** Cross-modal representation space is modeled as a non-stationary, context-fibered stratified mosaic $G_t(c) = (\mathcal{A}_t(c), E_t(c), T_t(c))$ over $c = (t_{\text{epoch}}, g_{\text{geo}}, s_{\text{soc}})$ (**Geertzian local-context conditioning**) containing basins, valleys, seams, ridges, bridges, sparse-degree peaks ($\deg \in \{1,2\}$), and true singularities ($\mathcal{S}_{\text{sing}}$). No global chart is stationary across all $c$, while local physical/logical/informational constraints remain binding; admissible local charts are ordered by $U_{\text{mech}}(a \mid c, \Omega) = I(X_a; Y_a \mid c, \Omega) / (\operatorname{MDL}(F_a \mid c) + \lambda_E \Delta E_{\text{fric}})$ with elastic flexibility $\Delta E_{\text{fric}} \le \delta_E$ inside bounded scope $\Omega$.
- **Core Falsifiable Hypothesis (`empirical_runs_executed = 0`):** The dual-airlock specialist system $(\Pi_{\text{in}}, \Phi_\theta, \Pi_{\text{out}})$ with $\lambda_{\text{gen}}=0$, reversible `0/1/X` host clutches, and 1-hop long-context factorization *might* achieve strictly positive batched accuracy/seam-recall per wall-ms and per Joule over both smooth generalist baselines and zero-weight deterministic micromachine baselines ($\Phi_{\text{det},0}$ + BM25/SQLite 1-hop + scalar entropy/margin gates) under `0.0` bystander drift, $\max_l \|h_l^{\text{joint}}\|_2 / \|h_l^{\text{base}}\|_2 \le \gamma_{\max}$, and LOO pruning.

---

## 1. Epistemic Partition Over Registry Entries

Every artifact $r \in \mathcal{R}$ carries an immutable label $\ell(r) \in \mathcal{E}$ where:

$$\mathcal{E} = \{\texttt{VERIFIED\_REPRODUCIBLE},\; \texttt{HYPOTHESIZED},\; \texttt{FAILED},\; \texttt{NEEDS\_LOCAL\_CONTEXT\_TRIAL}\}$$

Invariants:
1. $\ell(r) = \texttt{VERIFIED\_REPRODUCIBLE} \iff \exists\ \text{public } (\text{repo}, \text{sha}, \text{PVFT script } \pi)$ such that $\pi(\text{data}) = \text{PASS}$ under frozen SHA-256 checksums.
2. $\ell(r) = \texttt{FAILED} \iff \exists\ \text{public counterexample } c$ violating a pre-registered inequality of $r$.
3. $\ell(r) = \texttt{HYPOTHESIZED} \iff \text{empirical\_runs\_executed}(r) = 0 \land \text{prior}(r) = S_0$.
4. $\ell(r) = \texttt{NEEDS\_LOCAL\_CONTEXT\_TRIAL} \iff \text{domain chart } U_{\text{loc}}$ requires non-public or domain-local data external to this repository.

---

## 2. State Space and Modality Partition

Let the modality index set be:

$$\mathcal{M}_{\text{mod}} = \{\texttt{text},\; \texttt{audio\_speech},\; \texttt{image},\; \texttt{video},\; \texttt{geometry\_3d\_spatial},\; \texttt{code\_symbolic\_math},\; \texttt{multimodal\_joint}\}$$

For each modality $\mu \in \mathcal{M}_{\text{mod}}$, define four typed spaces plus three cross-space operator families:

1. **Flat Map Space** $\mathcal{U}_\mu^{\text{flat}}$ (`maps/flat/<mu>/`): bounded local charts $U_a \subset \mathbb{R}^{d_{\text{flat}}(\mu)}$ or exact discrete tables/JSONPath trees/byte spans with finite support $\operatorname{diam}(U_a) \le D_{\max}$. For visual/spatial modalities (`image`, `video`, `geometry_3d_spatial`), $\mathcal{U}_\mu^{\text{flat}}$ decomposes into **separate physical G-buffer and chromatic channel maps** emitted wide offline and reduced via LOO channel pruning ($I(c_k; h \mid c_{-k}) \le \epsilon$):
   $$\mathcal{U}_{\text{vis}}^{\text{flat}} = \Big(I_{L^\star},\; \{\text{RGB}, \text{CMYK}, \text{Lab}_{\text{opp}}\},\; z(x,y),\; \hat{n}(x,y) \in S^2,\; \rho(x,y),\; S(x,y),\; (r, m),\; (u,v),\; \mathbf{1}_{\text{occ}}\Big)$$
   where height map $z(x,y)$ (minimal 2.5D depth gradient, strictly distinct from luminance $I = \rho(\hat{n}\cdot\hat{\ell})$) satisfies the exact Frankot–Chellappa / Hodge $H^1$ curl integrability check:
   $$\partial_y(\partial_x z) - \partial_x(\partial_y z) = 0 \qquad (\text{nonzero curl} \implies \text{occlusion cliff / impossible surface / seam singularity } \mathcal{S}_{\text{sing}}).$$
   **Metamer Nullspace Law (Jordan et al., 2010; Lee & Ng, SIGGRAPH 2024):** Any rank-$k$ Ingress sensor/tokenizer projection $P_k: S(\lambda) \to \mathbb{R}^k$ permanently collapses $\ker(P_k)$ into metamers ($P_k(S_1) = P_k(S_2)$ with $S_1 \ne S_2$). Thus deterministic `RGB -> CMYK`/`L*a*b*` re-parametrizations stay strictly inside $\operatorname{im}(P_3)$ (testing coordinate-axis alignment only); probing a genuine 4th chromatic dimension requires $\ge 4$-band spectral inputs (`RGB+NIR`, `Sentinel-2`, hyperspectral, or metamer pairs $S_1 - S_2 \in \ker(P_3) \setminus \ker(P_4)$) plus post-receptoral excitation verified via LOO pruning.
2. **Projected Map Space** $\mathcal{V}_\mu^{\text{proj}}$ (`maps/projected/<mu>/`): latent/ambient manifold coordinates $y \in \mathcal{M}_\mu \subset \mathbb{R}^{d_{\text{proj}}(\mu)}$ or cross-model Stiefel/Procrustes spaces $\mathbb{R}^d / O(d)$.
3. **Flat Tokenizer Space** $\mathcal{T}_\mu^{\text{flat}}$ (`tokenizers/flat/<mu>/`): deterministic lossless or exact-error-bounded codecs $\tau_\mu^{\text{flat}}: \mathcal{X}_\mu \to \Sigma_\mu^\star$ (byte/BPE/exact AST/canonical geometry/deterministic LPC).
4. **Projected Tokenizer Space** $\mathcal{T}_\mu^{\text{proj}}$ (`tokenizers/projected/<mu>/`): discrete/continuous latent tokenizers $\tau_\mu^{\text{proj}}: \mathcal{X}_\mu \to \mathcal{Q}_\mu^\star \times \mathbb{R}^{d_z}$ (RVQ codec tokens e.g. `12.5 Hz`, patch tokens, VQ/VAE latent codes).
5. **Operator Registry** (`bridgers_collars_lenses/`):
   - **Bridgers** $\mathcal{B}$: forward/inverse/transition maps $(F_a, F_a^{-1}, g_{ba}, q_\phi, p_\psi, \hat{Q} \in O(d), \mathcal{L}_{\text{loop}})$.
   - **Collars** $\mathcal{C}$: bounded-norm reversible guards ($\tanh(s_i)$ with $s_i(0)=0$, RMS collar $\gamma_{\max}$, concurrent bitmasks $m_{b,i} \in \{0,1,X\}$, MingKwai deadbands $[\tau_{\text{off}}(t), \tau_{\text{on}}(t)]$, `S=0` Airlocks $\Pi_{\text{in}}, \Pi_{\text{out}}$, deterministic LPC/ledger hard keys).
   - **Lenses** $\mathcal{L}$: inspection/diagnostic readouts (Dual-Weight SwiGLU pullback $(\hat{w}_g, \hat{w}_u)$, HodgeRank $H^1$ curl $\|f_{\text{curl}}\|_W$, cycle/triple residuals $e_{\text{cyc}}, e_{\text{tri}}$, halo leakage $H_{\text{halo}}$, Anti-Hindsight early-abort logit $p_X(t)$).
6. **Sample Verification Spaces** (`samples/`):
   - **Perceptual A/B Contrast Space** (`samples/human_ab/<mu>/`): paired $(x_A, x_B)$ outputs per modality $\mu \in \mathcal{M}_{\text{mod}}$ (visual: `image`, `video`, `text`, `geometry_3d_spatial`; auditory: `audio_speech`; symbolic/joint: `code_symbolic_math`, `multimodal_joint`) with deterministic ground-truth diff metrics (WER, RMS ratio, pYIN voicing, PSNR/SSIM/temporal flicker, cycle residual) permitting direct human hear/see/read A/B sensory inspection.
   - **Specialist Linguistics Contrast Space** (`samples/hardcore_linguistics/{phonetics_prosody,morphology_typology,orthography_tokenizer_seams}/`): constant-carrier reiterant contours (`eenah`/`zohzoh`/`shfsh`), $F_0 = 0$ voiceless seams, family-stratified OOD typological matrices, and non-Latin / agglutinative tokenizer-boundary minimal pairs (disjoint from generic ML benchmarks).

The engine state at discrete step $t \in \mathbb{N}$ is the tuple:

$$\mathcal{S}_t = \Big(\mathcal{A}_t,\; \{U_a\}_{a \in \mathcal{A}_t},\; \{F_a, F_a^{-1}\},\; \{g_{ba}\}_{(a,b)\in E_t},\; \mathcal{L}_{\text{VL},t},\; \mathcal{N}_{\text{ngram},t},\; M_t,\; [\tau_{\text{off}}(t), \tau_{\text{on}}(t)]\Big)$$

where $G_t = (\mathcal{A}_t, E_t, T_t)$ is the chart-overlap simplicial 2-complex (vertices $a$, pairwise overlaps $(a,b) \in E_t$, triple overlaps $(a,b,c) \in T_t$), $\mathcal{L}_{\text{VL},t}$ is an append-only hash-chained exact ledger, $\mathcal{N}_{\text{ngram},t}$ is an exact $n$-gram index, and $M_t \in \{0, 1, X\}^{B \times M}$ is the concurrent per-stream feature bitmask matrix over $B$ active streams and $M$ atomic elements.

### 2.1 Stratified Mosaic Topology (Non-Global-Manifold Connectivity)

$G_t = (\mathcal{A}_t, E_t, T_t)$ is **not** assumed to form a globally smooth, uniformly connected manifold. With chart residual potential $\phi(a) = e_{\text{cyc}}(a)$ and edge discrepancy 1-cochain $f \in C^1(G_t; \mathbb{R})$, the mosaic explicitly classifies and connects heterogeneous topological strata:

- **Basins & Valleys:** local minima $\mathcal{V}_{\text{basin}} = \{a : \phi(a) \le \tau_{\text{cyc}} \land \forall (a,b)\in E_t,\; \phi(a) \le \phi(b)\}$ linked by low-discrepancy paths $\gamma = (a_0,\dots,a_m)$ with $\max_r |f(a_r, a_{r+1})| \le \tau_{\text{val}}$.
- **Seams:** overlap edges $(a,b)\in E_t$ with transition discrepancy $\|g_{ba}(x) - x\|_2 > \tau_{\text{seam}}$ or nonzero triangle coboundary $|(\delta_1 f)(a,b,c)| > \tau_{H^1}$.
- **Ridges:** separating barriers $R \subset \mathcal{A}_t$ between distinct basins where direct transport exhibits high skew tax $\Delta_{\text{skew}}$ or $\phi(a) > \tau_{\text{ridge}}$.
- **Bridges:** narrow cut-edges / articulation transitions $e \in E_t$ whose removal increases connected components $\beta_0(G_t \setminus \{e\}) > \beta_0(G_t)$ or breaks cross-basin reachability.
- **Sparse-Degree Peaks:** valid charts $a \in \mathcal{A}_t$ with $\deg_{G_t}(a) \in \{1, 2\}$ (connected by only 1 or 2 verified transitions; uniform degree is never assumed).
- **True Singularities:** charts/loci $s \in \mathcal{S}_{\text{sing}}$ where $\sigma_{\min}(J_{F_s}) < \epsilon_{\text{sing}}$, $F_s^{-1}$ is non-unique (branch point / physical $F_0 = 0$ boundary), or harmonic cohomology $f_{\text{harm}} \in \ker(\Delta_1) \ne 0$ ($\beta_1(G_t) > 0$) obstructs global flattening.

**Hard Mosaic Invariant:** Operators in $\mathcal{B}, \mathcal{C}, \mathcal{L}$ MUST preserve seams, ridges, bridges, sparse-degree peaks ($\deg \in \{1,2\}$), and true singularities as explicit typed objects in $\mathcal{S}_t$; smooth interpolation across $\mathcal{S}_{\text{sing}}$ or unresolved curl $f_{\text{curl}} + f_{\text{harm}} \ne 0$ is forbidden (emit `X`).

### 2.2 Non-Stationary Conditioning Fiber & Bounded-Scope Friction-Energy Utility

Let $c = (t_{\text{epoch}}, g_{\text{geo}}, s_{\text{soc}}) \in \mathcal{C}_{\text{ctx}}$ index temporal epoch, geographic locus, and social/institutional convention. No chart, transition, or threshold is assumed globally stationary:

$$\mathcal{S}_t(c) = \Big(\mathcal{A}_t(c),\; \{U_a(c)\},\; \{F_a(\cdot \mid c), F_a^{-1}(\cdot \mid c)\},\; \{g_{ba}(\cdot \mid c)\},\; \mathcal{L}_{\text{VL},t},\; \mathcal{N}_{\text{ngram},t},\; M_t,\; [\tau_{\text{off}}(t;c), \tau_{\text{on}}(t;c)]\Big)$$

1. **Non-Uniform Mechanical Informational Utility:** Across admissible charts/encodings on a bounded scope $\Omega$, mechanical utility is strictly ordered by conditional mutual information per description length plus friction energy $\Delta E_{\text{fric}} \ge 0$ (Joules / FLOPs / batched wall-ms spent on residual correction, `ZOOM`, or collar damping):
   $$U_{\text{mech}}(a \mid c, \Omega) = \frac{I(X_a; Y_a \mid c, \Omega)}{\operatorname{MDL}(F_a \mid c) + \lambda_E\, \Delta E_{\text{fric}}(a \mid c, \Omega)}$$
2. **Bounded-Scope Elastic Flexibility:** Over bounded level and scope $\Omega$, a convention or chart perturbation $c \mapsto c'$ lies inside the admissible elastic neighborhood $\mathcal{N}_{\text{flex}}(\Omega, \delta_E)$ iff all scope hard invariants hold within bounded friction-energy cost $\delta_E$:
   $$\mathcal{N}_{\text{flex}}(\Omega, \delta_E) = \Big\{c' \in \mathcal{C}_{\text{ctx}} : \forall j \in \mathcal{I}_{\text{hard}}(\Omega),\; g_j(c') = \texttt{PASS} \;\land\; \Delta E_{\text{fric}}(\Omega; c \to c') \le \delta_E\Big\}$$
   Outside bounded scope $\Omega$ or across $\mathcal{S}_{\text{sing}}$, either $\Delta E_{\text{fric}}(\Omega; c \to c') > \delta_E$ or $\exists j \in \mathcal{I}_{\text{hard}}(\Omega)$ failing, triggering re-indexing to a new chart $U_{a'}(c')$ or `CHECK_SEAM` (`X`).

---

## 3. Dual-Airlock Closed Dynamical System

### 3.1 Ingress `S = 0` Airlock $\Pi_{\text{in}}$

$$\Pi_{\text{in}}: \mathcal{X}_{\text{raw}} \to \big(\mathcal{U}^{\text{flat}} \times \mathcal{H}_{\text{anchor}}\big) \cup \{X_{\text{reject}}\}$$

Deterministic preconditions (zero learned weights):
1. Strict schema parse (RFC-8259 finite JSON / exact coordinate bounds / canonical byte SHA-256 $h_{\text{in}} \in \{0,1\}^{256}$).
2. Exact ledger/n-gram lookup $\mathcal{L}_{\text{VL},t}(h_{\text{in}})$ executed before any neural forward pass.
3. Any malformed input, NaN/Inf, or schema violation emits $X_{\text{reject}}$ with $0$ neural FLOPs.

### 3.2 Specialist Core $\Phi_\theta$ (Unconstrained Generalist Loss)

Let $\Phi_\theta = (F_{\text{Qwen}}, \mathcal{K}_{\text{Inkling}}, q_\phi, p_\psi)$ be a compact specialist backbone (`Qwen` dense $0.8\text{B}/1.7\text{B}$ + `Inkling` $K$-pass recurrent block + continuous VAE encoder/decoder $q_\phi(z \mid x) = \mathcal{N}(\mu_\phi(x), \operatorname{diag}(\sigma_\phi^2(x)))$, $p_\psi(x \mid z)$).

The training objective **omits** generalist language-modeling preservation ($\lambda_{\text{gen}} = 0$):

$$\mathcal{L}_{\text{specialist}}(\theta) = \lambda_{\text{cyc}}\,\mathbb{E}[e_{\text{cyc}}] + \lambda_{\text{tri}}\,\mathbb{E}[e_{\text{tri}}] + \lambda_{H^1}\,\mathbb{E}[\|f_{\text{curl}}\|_W^2] + \lambda_{\text{halo}}\,\mathbb{E}[\|H_{\text{halo}}\|_1] + \lambda_{\text{VAE}}\,\mathcal{L}_{\text{ELBO}} + \lambda_{\text{act}}\,\mathcal{L}_{\text{op}}$$

$$\mathcal{L}_{\text{ELBO}}(x) = -\mathbb{E}_{z \sim q_\phi(z|x)}[\log p_\psi(x \mid z)] + \beta\, D_{\text{KL}}\!\big(q_\phi(z \mid x)\,\|\,\mathcal{N}(0, I_{d_z})\big)$$

Specialist action space is restricted strictly to four operations $\mathcal{O} = \{\texttt{FWD}, \texttt{INV}, \texttt{ZOOM}, \texttt{CHECK\_SEAM}\text{ (}X\text{)}\}$:

1. **`FWD` (Flat $\to$ Projected Condensation):**
   $$z_a \sim q_\phi(z \mid x_a), \qquad y_a^{(0)} = F_a(x_a, z_a), \qquad y_a^{(k)} = y_a^{(k-1)} + \tanh(s_k)\,\Delta_{\text{loop}}(y_a^{(k-1)}),\quad k=1,\dots,K_a$$
2. **`INV` (Projected $\to$ Flat Pullback / Gain Compensation):**
   $$\hat{x}_a = F_a^{-1}(y_a^{(K_a)}), \qquad g_{ba}(x_a) = F_b^{-1}(F_a(x_a, z_a))\quad \forall x_a \in U_a \cap U_b$$
3. **`ZOOM` (Finer Flat-Chart Request):**
   $$\text{trigger}_{\texttt{ZOOM}}(x_a) = \mathbb{I}\!\Big[\operatorname{tr}\!\big(\operatorname{diag}(\sigma_\phi^2(x_a))\big) > \tau_{\text{var}} \;\lor\; \|I_a - G_{\text{shutter},a} \odot (K_{\text{PSF}} * B_a)\|_2 > \tau_{\text{blur}}\Big]$$
   Emits sub-chart bounds $U_{a'} \subset U_a$ with $\operatorname{diam}(U_{a'}) \le \rho \operatorname{diam}(U_a)$, $\rho \in (0, 1)$, to $\Pi_{\text{in}}$.
4. **`CHECK_SEAM` / `X` (Contradiction / Interference Escalation):**
   $$\text{trigger}_{X}(a,b,c) = \mathbb{I}\!\Big[e_{\text{cyc}} > \tau_{\text{cyc}} \;\lor\; e_{\text{tri}} > \tau_{\text{tri}} \;\lor\; \frac{\|f_{\text{curl}}\|_W}{\|f\|_W + \varepsilon} > \tau_{H^1} \;\lor\; \|H_{\text{halo}}\|_\infty > \tau_{\text{halo}} \;\lor\; p_X(t) \ge \tau_X\Big]$$

### 3.3 Egress `S = 0` Deterministic Airlock $\Pi_{\text{out}}$

Every candidate state from $\Phi_\theta$ passes through four zero-weight deterministic oracles before ledger commit:

1. **Round-Trip & Triple-Overlap Cycle Residuals (Huang & Guibas, 2013):**
   $$e_{\text{cyc}}(x_a) = \|x_a - F_a^{-1}(F_a(x_a))\|_2, \qquad e_{\text{tri}}(a,b,c) = \sup_{x \in U_a \cap U_b \cap U_c} \|g_{ac}(g_{cb}(g_{ba}(x))) - x\|_2$$
2. **Combinatorial HodgeRank $H^1$ Curl Decomposition (Jiang et al., 2011):**
   On $G_t = (\mathcal{A}_t, E_t, T_t)$ with coboundary operators $\delta_0: \mathbb{R}^{|\mathcal{A}_t|} \to \mathbb{R}^{|E_t|}$ and $\delta_1: \mathbb{R}^{|E_t|} \to \mathbb{R}^{|T_t|}$ ($\delta_1 \delta_0 = 0$) and edge-weight inner product $\langle u, v \rangle_W = u^\top W v$:
   $$f = f_{\text{grad}} + f_{\text{curl}} + f_{\text{harm}}, \qquad f_{\text{grad}} \in \operatorname{im}(\delta_0),\quad f_{\text{curl}} \in \operatorname{im}(\delta_1^\ast),\quad f_{\text{harm}} \in \ker(\Delta_1)$$
   where $\Delta_1 = \delta_0 \delta_0^\ast + \delta_1^\ast \delta_1$ is the 1-Laplacian. Invariant: $\langle f_{\text{grad}}, f_{\text{curl}} \rangle_W = \langle f_{\text{grad}}, f_{\text{harm}} \rangle_W = \langle f_{\text{curl}}, f_{\text{harm}} \rangle_W = 0$.
3. **Dual-Layer Mini-LED PSF Condensation & Halo Operator:**
   For fine flat field $I \ge 0$, coarse projected zone grid $B = P_{\texttt{FWD}}(I) \ge 0$, and known non-negative PSF kernel $K_{\text{PSF}}$:
   $$\hat{B} = K_{\text{PSF}} * B, \qquad G_{\text{shutter}} = \frac{I}{\hat{B} + \varepsilon}, \qquad H_{\text{halo}} = \hat{B} \odot \big(1 - \mathbf{1}_{\operatorname{supp}(I)}\big)$$
4. **Monotonic Commit-or-Keep Ledger Transition:**
   $$\mathcal{L}_{\text{VL},t+1} = \begin{cases} \operatorname{append}(\mathcal{L}_{\text{VL},t},\; \text{receipt}(t)) & \text{if } \Pi_{\text{out}}(\text{cand}_t) = \texttt{ACCEPT} \\ \mathcal{L}_{\text{VL},t} & \text{otherwise (emit } X \text{)} \end{cases}$$

---

## 4. Concurrent Frozen-Host Clutch, Hysteresis, and Atomic Element Algebra

For a shared frozen host $F_0$ serving concurrent batch $\mathcal{B} = \{1, \dots, B\}$ with atomic elements $\{E_i\}_{i=1}^M$:

1. **Step-0 Identity & Masked Residual Update (Additive & Lie-Algebra Orthogonal Elements):**
   $$s_i(0) = 0 \implies \tanh(s_i(0)) = 0, \qquad h_b^{(k+1)} = h_b^{(k)} + \sum_{i=1}^M \mathbb{I}[m_{b,i} = 1]\,\tanh(s_i)\,\Delta_i(h_b^{(k)})$$
   For a zero-gradient closed-form prefill-only same-model rotation element $E_{\text{proc}}$ (`only_first_pass=True`, extending Comito `59bc7469`), preserve the $(d - r_{\text{eff}})$ orthogonal complement at **exact identity** (avoiding rank-truncated nullspace zeroing when $N < d$) via Lie-algebra interpolation on $\mathfrak{so}(d)$ ($\Omega^\top = -\Omega$):
   $$R_a(s_i) = \exp\!\big(\tanh(s_i)\,\Omega_a\big) \in SO(d), \qquad s_i = 0 \implies R_a(0) = I_d, \qquad \hat{h}_b = \mu_{\text{tgt},a} + \big(h_b - \mu_{\text{src},a}\big) R_a(s_i)^\top$$
   applied **only** on streams/prompts with $m_{b,\text{proc}} = 1$ (leaving framed/OOD prompts at $m_{b,\text{proc}} = 0$ to bound `R -> W` collateral damage).
2. **Bystander Bit-Exactness Invariant:**
   $$\forall b_0 \in \mathcal{B}:\quad m_{b_0, \cdot} = \mathbf{0} \implies \operatorname{tok}(b_0 \mid \mathcal{B}) \equiv \operatorname{tok}(b_0 \mid \{b_0\})$$
3. **Contraction Gate (Loop Brake):**
   $$k \mapsto k+1 \iff \big(k < K_{\max}\big) \land \big(\|\Delta_b^{(k)}\|_2 < \alpha \|\Delta_b^{(k-1)}\|_2\big),\quad \alpha \in (0, 1); \qquad \text{else } m_{b,\text{loop}} \leftarrow X$$
4. **Rolling Telescoping MingKwai Hysteresis:**
   Partition keys $\mathcal{K} = \mathcal{K}_{\text{hard}} \sqcup \mathcal{K}_{\text{soft}}$ ($\mathcal{K}_{\text{hard}}$: exact ledger/schema/bystander, slack $= 0$). Over rolling calibration window $W_t$ with split-conformal bounds $\tau_{\text{off}}(t) < \tau_{\text{on}}(t)$:
   $$a_t = \begin{cases} 1 & u_t \ge \tau_{\text{on}}(t) \\ 0 & u_t \le \tau_{\text{off}}(t) \\ a_{t-1} & \tau_{\text{off}}(t) < u_t < \tau_{\text{on}}(t) \end{cases}, \qquad |\{s \in W_t : a_s \ne a_{s-1}\}| > c_{\max} \implies a_t \leftarrow X$$
5. **Joint-Stack RMS Collar & Leave-One-Out (LOO) Pruning Ratchet:**
   $$\max_{l} \frac{\|h_l^{\text{joint}}\|_2}{\|h_l^{\text{base}}\|_2} \le \gamma_{\max}, \qquad U_{\text{batched}}(\mathcal{E}) = \frac{\operatorname{Acc}(\mathcal{B})}{\mathbb{E}\big[\max_{b \in \mathcal{B}} T_b\big]}$$
   Evict $E_i$ iff $U_{\text{batched}}(\mathcal{E}) - U_{\text{batched}}(\mathcal{E} \setminus \{E_i\}) \le \epsilon$.
6. **Atomized Internal Stream-Budget Functionals (Counterfactual / Mirror / Parliament Management; adapted from Callosum *Arbor I*, Dec 16, 2026):**
   - **Fixed-Slot Width–Depth Allocator (Single Captured Verify Graph):**
     $$B_{\text{width}}(t) \cdot D_{\text{depth}}(t) \le V_{\text{slot}}$$
     Allocating $V_{\text{slot}}$ to wide shallow counterfactual/mirror trees under high uncertainty/curl vs narrow deep rollouts under basin consensus.
   - **Pre-Verify `X`-Pruning to Minimum Captured Bucket:**
     $$S_{\text{active}}(t) = \sum_{b \in \mathcal{B}} \mathbb{I}[m_{b, \cdot} \ne X]\, s_b(t), \qquad S_{\text{bucket}}(t) = \min\{S \in \mathcal{S}_{\text{captured}} : S \ge S_{\text{active}}(t)\}$$
   - **Hardware-Roofline Policy Functional & Break-Even Handoff Gate:**
     $$\pi^\star = \arg\max_{\pi \in \Pi_{\text{feasible}}(\mathcal{I}_{\text{hard}})} \frac{\operatorname{Acc}(\pi)}{\mathbb{E}[J_{\text{tok}}(\pi;\,\text{hw}, B, L)]}, \qquad \text{handoff}_{\text{KV}} = 1 \iff \Delta T_{\text{exposed}}(\text{link}, L) < \Delta T_{\text{decode\_saved}}(\text{hw}, L_{\text{out}})$$
     **Kill:** Falsified if a short fixed chain or static per-stream budget achieves $\ge$ accuracy per Joule and per batched wall-ms across multi-stream loads ($B \in \{1, 2, 4, 8, 16\}$).
7. **Atomized Spectral Functional Groups (adapted from Dai, Li & Schuurmans, Dec 2026; strictly fiber-local under `S = 0`):**
   - **Fiber-Local PMI Operator (`FG-1`):** Inside a single chart basin $U_a(c)$ (NOT globally across seams/singularities), paired views $(x, x')$ define local kernel $\frac{P(x, x' \mid c)}{P(x \mid c) P(x' \mid c)} = \langle \phi_a(x), \phi_a(x') \rangle$, unique up to $O(d)$ across model families sharing the same conditional operator.
   - **Parametrization-Matched Readout Invariant (`FG-2`):** Whenever an asymmetric projector or multiplicative gate sits between encoder and inner product, the readout lens MUST invert/match that parametrization (linear probe for linear layers; Dual-Weight SwiGLU pullback $(\hat{w}_g, \hat{w}_u)$ for sparse switches; attention head for patch decoders).
   - **Shared-Output Condition Alignment (`FG-3`):** In $\log P(y \mid p, \bar x) \propto \upsilon(p, \bar x)^\top \psi(y)$ with prompt-invariant $\psi(y)$, chart-local prefill rotation $R_a(s_i)$ acts strictly on condition features $\upsilon$ to align with frozen $\psi(y)$.
   - **Unbiased Small-Batch Pairwise U-Statistic (`FG-4`):** Drop $i = j$ self-pairs in squared covariance penalties ($\frac{1}{B(B-1)}\sum_{i \ne j} a_i a_j$) to eliminate $O(1/B)$ bias for any batch size $B \ge 2$.
   - **Noise-Side Mirror Asymmetry (`FG-5`):** Clean-to-noisy `FWD` (diffusion-side, clean features kept) and noisy-to-clean `INV` (DAE-side, noisy features kept) are distinct mirror operators in $\exp(\upsilon(\text{cond})^\top \psi(\text{tgt}))$, never interchangeable.
   - **Orthonormal Fixed-Target Regression (`FG-6`):** Regressing $\phi_a(x)$ onto deterministic flat-chart Ingress statistics $h(x')$ through an orthonormal head requires `0` negative samples, `0` EMA copy, and `0` large-batch statistics (**Kill:** evict if finite-sample variance or downstream accuracy-per-ms underperforms plain local PCA/Procrustes or standard ELBO).
8. **Minimal Viable Operator Algebra (Dyad $\to$ Triad $\to$ Order-4 / $\mathbb{H}$ Under `S = 0` LOO Pruning):**
   - **Order 2 — Dyad (Minimal Atomic Element):** 1D vector/scalar shifts cannot express rotation, multiplicative gating, or cross-view PMI. Every atomic element in $\mathcal{B}, \mathcal{L}$ reduces to dyads: rank-$r$ outer products $U V^\top$, Procrustes $R = U V^\top$, sparse SwiGLU pairs $(w_g, w_u)$, planar rotation generators $\Omega = u v^\top - v u^\top \in \mathfrak{so}(d)$, and distinct U-statistic pairs $(i, j)$ ($i \ne j$).
   - **Order 3 — Triad (Minimal Obstruction & Control Functional):** A single edge $(a,b)$ is trivially self-consistent; curvature, holonomy, and seam contradiction require a 3-simplex $(a,b,c) \in T_t$: $e_{\text{tri}}(a,b,c) = \|g_{ac}\circ g_{cb}\circ g_{ba} - \mathrm{Id}\|$, Hodge $H^1$ curl $(\delta_1 f)(a,b,c) = f(a,b) + f(b,c) - f(a,c)$, and the minimal safe control alphabet $\{0, 1, X\}$.
   - **Order 4 — Quaternion / Non-Commutative Coupling ($\mathbb{H}$ / 4-Op Engine):** By Hurwitz's theorem, $\mathbb{H}$ ($\dim 4$, $\operatorname{Spin}(3)\cong SU(2)$) is the smallest non-commutative normed division algebra over $\mathbb{R}$, paralleling order-sensitive element composition $[E_1, E_2] \ne 0$ and the 4-op loop $\{\texttt{FWD}, \texttt{INV}, \texttt{ZOOM}, X\}$. **Hard `S = 0` LOO Kill:** Because $SO(d)$ for $d \gg 3$ is generated by 2D dyadic Givens planes ($\mathfrak{so}(2)$) rather than 3D quaternions, initialize strictly with Dyad (elements) + Triad (obstruction/`{0,1,X}` functionals) and retain explicit order-4 / quaternionic coupling **iff** non-commutative commutator or 3D $\mathbb{H}$-block terms exceed pure dyad+triad by $> \epsilon$ on batched accuracy-per-ms and per Joule.

---

## 5. Long-Context 1-Hop Factorization (Weak Native Multi-Hop Regime)

Let a frozen host $F_0$ support context length $L \le L_{\max}$ ($L_{\max} \gg 1$) with single-hop local extraction accuracy $p_1(L) = 1 - \varepsilon_1(L)$ and native $H$-hop attention accuracy decaying as:

$$\operatorname{Acc}_{\text{native}}(H, L) \le p_1(L)^H \exp(-\lambda_H L)$$

Decompose an $H$-hop query over a long input $X$ ($|X| = L$) into:
1. **Pass 1 (1-hop flat chart ingestion, $O(L)$):** partition $X = \bigsqcup_{a=1}^{N} U_a$ and extract anchor tuples into $\mathcal{L}_{\text{VL}}$ via $\Pi_{\text{in}}$ using strictly $H_{\text{model}} = 1$ per chart.
2. **Pass 2 (deterministic external composition, $0$ neural hops):** compose edges $g_{a_H, a_{H-1}} \circ \dots \circ g_{a_2, a_1}$ and verify $e_{\text{cyc}}, e_{\text{tri}}, \|f_{\text{curl}}\|_W$ in $\Pi_{\text{out}}$.
3. **Pass 3 (bounded `ZOOM` readback, $|U_{a^\star}| = L_{\text{loc}} \ll L$):** whenever $\Pi_{\text{out}}$ flags ambiguity or $\text{trigger}_{\texttt{ZOOM}} = 1$, feed only the bounded flat neighborhood $U_{a^\star}$ back to $F_0$ for a 1-hop read.

---

## 6. Conditional Mathematical Hypotheses (What This Engine *Might* Do — Unrun, `S = 0`)

No hypothesis below is claimed true. Each is a falsifiable inequality to be tested under strict blinding, Holm-Bonferroni multiplicity, and symmetric $99\%$ cluster-bootstrap CI exclusion around substantive threshold $\tau > 0$ (`ci_lo >= tau` $\to$ `YES`, `ci_hi < tau` $\to$ `NO`, straddling $\to$ `NOT_KNOWABLE`):

1. **$H_{\text{uplift}}$ (`PREREG-01`):** For dense $0.8\text{B}/1.7\text{B}/4\text{B}$ Qwen under monotonic MOPHD, Arm 1 (`tanh(s) U V^\top`) or Arm 2 (`dim=256` micro-cells) *might* satisfy:
   $$U_{\text{batched}}(\text{Arm}_k) - U_{\text{batched}}(\text{Arm}_0) \ge \tau_1 > 0 \quad \land \quad \forall j \in \mathcal{I}_{\text{hard}},\; g_j(\text{Arm}_k) \ge g_j(\text{Arm}_0)$$
   - **Kill:** falsified if $U_{\text{batched}}(\text{Arm}_0) \ge U_{\text{batched}}(\text{Arm}_k) - \tau_1$.
2. **$H_{\text{abort}}$ (`PREREG-01` Arm 3):** Anti-Hindsight `X` head $p_X(t) = \sigma(w_X^\top V^\top h_t + b_X)$ triggered at $t \in [10, 50]$ *might* satisfy at matched escalation rate $r_X$:
   $$U_{\text{batched}}(\text{Arm}_3 \mid r_X) - U_{\text{batched}}(g_{\text{scalar}} \mid r_X) \ge \tau_X > 0$$
   - **Kill:** falsified if zero-weight $g_{\text{scalar}}(t) = \mathbb{I}[H(p_t) > \tau_H \lor (z_{(1)}-z_{(2)}) < \tau_m \lor \text{ngram\_rep}(t)]$ ties or exceeds $\text{Arm}_3$.
3. **$H_{\text{clutch}}$ (`PREREG-02`):** Per-stream masked `0/1/X` clutch + rolling telescoping deadband $[\tau_{\text{off}}(t), \tau_{\text{on}}(t)]$ *might* satisfy simultaneously:
   $$\text{bystander\_diff} = 0, \qquad \max_l \frac{\|h_l^{\text{joint}}\|_2}{\|h_l^{\text{base}}\|_2} \le \gamma_{\max}, \qquad U_{\text{batched}}(\text{Clutch+VL+ngram}) - \max_{b \in \mathcal{B}_0} U_{\text{batched}}(b) \ge \tau_2 > 0$$
   where $\mathcal{B}_0 = \{\text{always-OFF}, \text{always-ON}, \text{static-hysteresis}, \text{param-matched LoRA}, \text{VL+ngram alone}, \text{zero-weight scalar gate}\}$.
   - **Kill:** falsified if any invariant fails or any baseline in $\mathcal{B}_0$ ties within $\tau_2$.
4. **$H_{\text{atlas}}$ (`PREREG-03`):** The dual-airlock specialist $\Phi_\theta$ (with $\lambda_{\text{gen}} = 0$) *might* satisfy at matched FPR $\le \alpha_0$:
   $$\frac{\operatorname{Recall}_{\text{seam}}(\Phi_\theta)}{\mathbb{E}[T_{\text{batch}}(\Phi_\theta)]} - \frac{\operatorname{Recall}_{\text{seam}}(\Phi_{\text{det},0})}{\mathbb{E}[T_{\text{batch}}(\Phi_{\text{det},0})]} \ge \tau_3 > 0$$
   where $\Phi_{\text{det},0}$ is the zero-weight deterministic baseline (local PCA + orthogonal Procrustes + exact $e_{\text{cyc}}, e_{\text{tri}}$ + exact HodgeRank $H^1$ + exact PSF deconvolution).
   - **Kill:** falsified if $\Phi_{\text{det},0}$ ties or wins — where $\Phi_{\text{det},0}$ explicitly includes classical zero-weight baselines: **Tissot (1881)** Jacobian-SVD distortion $\omega = 2\arcsin((a-b)/(a+b))$ for `ZOOM`, **Helmert (1880) / Kron (1939)** seam-torn Schur stitching, **Discrete Morse–Smale (1925)** basin/ridge/peak extraction, **Eckmann (1944) / Jiang (2011)** Hodge $H^1$, **Hansen–Ghrist (2019)** Cellular Sheaf Laplacian $L_{\mathcal{F}}$, **Wahba/Kabsch** proper $SO(d)$, and **Brown (1958)** bundle adjustment; evict VAE if Tissot `ZOOM` or no-VAE LOO ties within $\epsilon$; evict Inkling looper if single-pass dense Qwen ties batched wall-ms.
5. **$H_{\text{1hop-LC}}$ (`PREREG-03` Long-Context Factorization):** At $H \ge 3$ and $L \in [32\text{k}, L_{\max}]$, atlas-factored 1-hop execution with $m$ `ZOOM` calls *might* satisfy:
   $$\operatorname{Acc}_{\text{atlas}}(H, L) \ge (1 - \varepsilon_1(L_{\text{loc}}))^m \gg \operatorname{Acc}_{\text{native}}(H, L) \quad \land \quad U_{\text{batched}}(\text{atlas}) - U_{\text{batched}}(\text{BM25/SQLite + 1-hop}) \ge \tau_{\text{LC}} > 0$$
   - **Kill:** falsified if deterministic zero-weight BM25/SQLite index + 1-hop prompt matches or exceeds $U_{\text{batched}}(\text{atlas})$.
6. **$H_{\text{univ-eenah}}$ (`PREREG-04` Cross-Modality Constant-Carrier Equivalence):** For each modality $\mu \in \mathcal{M}_{\text{mod}}$, fixing symbol/semantic carrier $w = w_0$ ($\operatorname{Var}_p(f_{\text{sym}}(w_0)) = 0$) while sweeping modulation $p$ *might* yield cross-family FIT-only rigid $O(d)$ alignment on unseen carrier $w'$ across $\ge 3$ pure-OSI families ($r_F \ge 0.25$, $p_{\text{Holm}} < 0.01$, $\text{ci\_lo} \ge 0.25$, $\Delta_{\text{skew}} \le 0.05$) and strict collapse on physical signal-zero singularity $p_{\text{null}}$.
   - **Kill:** universal *"for ALL modalities"* claim is falsified (`NO`) if even ONE modality cleanly adjudicates `NO` ($\text{ci\_hi} < 0.25$ with calibrated positive control), partitioning continuous physical basins from discrete symbolic seams.
7. **$H_{\text{pool-cleaner}}$ (`PREREG-05` Reverse Channel Sweep & Bounded Repair):** Running zero-weight Egress oracles (Frankot–Chellappa curl, HodgeRank $H^1$, $H_{\text{halo}}$, $e_{\text{cyc}}$, $\operatorname{Cov}(\nabla\rho, \nabla S)$) + closed-form SVD matching against extant charts in reverse over diffusion/DiT outputs *might* localize and deterministically remove/route-around channel artifacts with `0.0` drift on clean `m=0` tiles.
   - **Kill:** if zero-weight deterministic post-decode projection ties or beats internal neural/DiT latent surgery, kill neural surgery and retain only the deterministic sweep; kill any repair degrading clean-tile fidelity or breaching $\gamma_{\max}$.
