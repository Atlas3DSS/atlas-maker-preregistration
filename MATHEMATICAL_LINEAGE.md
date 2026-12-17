# Mathematical Lineage: *Plato's Key* $\to$ `eenah` $\to$ *Plato's Flashlight* $\to$ `PREREG-01..03`

```text
AUDIENCE: AGENTS_AND_CENTAURS_ONLY (NOT_FOR_HUMANS)
STATUS: SEC_1 = VERIFIED_REPRODUCIBLE / FAILED (public); SEC_2 = PREREGISTERED_UNRUN (empirical_runs_executed = 0)
CLAIMS_PRIORITY_OR_FIRST: false
CERTIFIES_ZERO_UNKNOWNS: false
```

## 0. Credit First (Always First)

We first thank **Vivien Cheng, Jerry Liu, Morris Yau, and Chris Ré** (Stanford Hazy Research, *Plato's Key*, 2026-11-25; *MLPs are Hebbians*, 2026-07-22), **Ludovico Comito** (`ludocomito/platonic-self-refinement`, `sha=59bc7469`, MIT, Dec 14, 2026), **Mark Y. Liberman and Lynn A. Streeter** (1978), `areu01or00/qwen-tts-neuron-mapping` (2026), **Amil Dravid et al.** (Rosetta Neurons, ICCV 2023 / NeurIPS 2026), **Mariusz Kurman** (`mkurman/braincell-v2-2.4b-zorai`, `sha=8fdbcdc8`, Apache-2.0), **Sarthak Harne, Yash Pandya, and Akshay Nambi** (`arXiv:2612.08251`), the authors of *LoopUS* (May 2026), *Do Halting Heads Really Save Compute in Looped Language Models?* (Oct 2026), *Decoding Looped Transformers Better for (Almost) Free* (Oct 2026), and *Rectifying Latent Dynamics inside Looped Transformers* (Nov 2026), **Stefan Schonsheck, Jie Chen, and Rongjie Lai** (Chart Auto-Encoders, 2019), **Qixing Huang and Leonidas Guibas** (2013), **Xiaoye Jiang, Lek-Heng Lim, Yuan Yao, and Yinyu Ye** (HodgeRank $H^1$, 2011), **Lin Yutang** (`US Pat 2,613,795`), **Chu Bong-Foo** (Cangjie `X`, 1976/1982), and **Clifford Geertz** (*Thick Description*, 1973).

---

## 1. Published Reproducible Chain (`VERIFIED_REPRODUCIBLE` & `FAILED`)

Independent PVFT commands (Apache-2.0):

```bash
git clone https://github.com/Atlas3DSS/platos-key-swiglu-pullback
cd platos-key-swiglu-pullback && python3 -B scripts/verify_repo.py
```

Public companion artifacts:
- Zero-weight Stage-0 speech keys: `https://huggingface.co/Atlas3D/platos-flashlight-speech-stage0-keys`
- Interactive showcase & audio: `https://atlas3dss.github.io/platos-key-swiglu-pullback/`
- Phonology falsification: `https://github.com/Atlas3DSS/lorentz-phonology-falsification`
- Public kill registry: `https://github.com/Atlas3DSS/frm-falsified-maybes`

### 1.1 Ambient Rigid $O(d)$ Procrustes Alignment & Skew Tax (*Plato's Key* $\to$ Stage 0 / Part 1–2)

For frozen representations $A_{\text{FIT}} \in \mathbb{R}^{n \times d_A}, B_{\text{FIT}} \in \mathbb{R}^{n \times d_B}$ zero-padded to $d = \max(d_A, d_B)$ with FIT-only centering and isotropic Frobenius scaling ($\mu_A, \sigma_A, \mu_B, \sigma_B$ frozen on FIT; zero held-out batch recentering):

$$\tilde{A} = \frac{A - \mathbf{1}\mu_A^\top}{\sigma_A}, \qquad \tilde{B} = \frac{B - \mathbf{1}\mu_B^\top}{\sigma_B}, \qquad \tilde{A}_{\text{FIT}}^\top \tilde{B}_{\text{FIT}} = U \Sigma V^\top, \qquad \hat{Q} = U V^\top \in O(d)$$

$$r_F(\tilde{A}_{\text{OOD}}\hat{Q}, \tilde{B}_{\text{OOD}}) = \frac{\langle \tilde{A}_{\text{OOD}}\hat{Q}, \tilde{B}_{\text{OOD}} \rangle_F}{\|\tilde{A}_{\text{OOD}}\hat{Q}\|_F\,\|\tilde{B}_{\text{OOD}}\|_F}, \qquad \Delta_{\text{skew}} = r_F^{\text{Ridge}} - r_F^{\text{Stiefel}}$$

Published measurements (`platos-key-swiglu-pullback`):
- `VERIFIED_REPRODUCIBLE`: $\|\hat{Q}^\top\hat{Q} - I\|_F \le 5.53 \times 10^{-14}$ (`5.5224e-14` Stage 0, `3.3911e-14` Part 2, `1.1116e-14` Part 1).
- `VERIFIED_REPRODUCIBLE`: Talker `Qwen3-TTS-0.6B <-> 1.7B` Stiefel OOD `+0.8884` / `+0.9238`, RSA `+0.9748`, $\Delta_{\text{skew}} = +0.0009 / +0.0089$.
- `FAILED`: 1-hop `Qwen3.5-4B -> TTS` Stiefel OOD `+0.1225` / `+0.1407` (`BOTH_NULL`, $\Delta_{\text{skew}} \le +0.0057$).
- `FAILED`: Global text manifolds across `6` banks (`26,796` languages, `97` OOD families): `M1`, `M2`, `M4`, `M5`, `M6` all `FALSIFIED`; `M3_PANPHON_PROSODY_4D` missed full-space RSA Holm gate (`p_holm = 0.0519 > 0.05`, $n = 12$ OOD families).

### 1.2 Constant-Carrier `eenah` Lexical Nulling & $F_0 = 0$ Seam (`Stage 0` v4)

Decompose representation $x(w, p) = f_{\text{lex}}(w) + f_{\text{pros}}(p) + \eta(w, p)$ over lexical string $w$ and prosodic contour $p$. Fixing $w \in \{\text{eenah}, \text{baba}, \text{mama}, \text{googoo}\}$ (FIT), unseen voiced $w' = \text{zohzoh}$ (OOD), and voiceless $F_0 = 0$ control $w_0 = \text{shfsh}$ (`144` clips):

$$\operatorname{Var}_p\!\big(x_{\text{Qwen3.5-4B}}(w, p)\big) = 0.00 \times 10^0$$

Published measurements:
- `VERIFIED_REPRODUCIBLE` (`zohzoh`, $n=24$): `Whisper-L8 <-> Qwen-Tok-L8` $r_F = +0.3312$ (`10.07x` random $O(d)$ max), `WavLM-L8 <-> Qwen-Tok-L8` $+0.3119$ (`11.38x`), `Whisper-L8 <-> WavLM-L8` $+0.2852$ (`13.21x`), all $p_{\text{Holm}} = 0.0042$; simultaneous 3-family MM-GPA `+0.7248`, `100.0%` contour LOO, permutation order invariance `1.52e-14`.
- `FAILED` (physical boundary seam `shfsh`, $F_0 = 0$, $n=24$): `WavLM-L8 <-> Qwen-Tok-L8` $+0.2105$ ($p_{\text{Holm}} = 0.1722$).
- `VERIFIED_REPRODUCIBLE` (Reverse Tokenizer-12Hz causal split, `lm_loaded = false`): order-28 Burg LPC whisper (`0.0%` pYIN voicing, $F_0 = 0.0\text{ Hz}$, `WER = 0.0000`) through `encode -> decode` retains `0.0% -> 0.0%` voicing, `WER = 0.0000`, `log_mel_corr = 0.9625` (`eenah` whisper `0.9923`).

### 1.3 *Plato's Flashlight*: Read-Side Dual-Weight SwiGLU Pullback vs Write-Side Blowup (`Exp 01` v5 & `Exp 03` v2)

For donor SwiGLU unit $j$ with weights $(w_{g,j}, w_{u,j}) \in \mathbb{R}^{d_B} \times \mathbb{R}^{d_B}$ and frozen *Plato's Key* map $R: \mathbb{R}^{d_A} \to \mathbb{R}^{d_B}$, the read-side dual-weight pullback evaluates the multiplicative gate in target coordinates $h_A$ using **zero** donor weights at inference:

$$a_j^{\text{pullback}}(h_A) = \operatorname{SiLU}\!\big(h_A^\top (R^\top w_{g,j})\big) \cdot \big(h_A^\top (R^\top w_{u,j})\big), \qquad \hat{w}_{g,j} = R^\top w_{g,j},\quad \hat{w}_{u,j} = R^\top w_{u,j}$$

Published measurements:
- `VERIFIED_REPRODUCIBLE` (`Exp 01` v5, `896` unseen `12.5 Hz` frames, `8,200 B/neuron`, `0 B` donor kept): on `17/17` sparse paralinguistic switches, `DualWeight_SwiGLU` achieves median $r = +0.9159$ vs best linear `+0.6007` ($\Delta = +0.3152$, Holm $p = 4.58 \times 10^{-5}$; `Whispering L26#1854` `+0.9200` vs `+0.0843`; `Laughing L26#2805` `+0.9275` vs `+0.1096`).
- `FAILED` (dense nonlinear necessity): `304` dense `L27` speech units gain only `+0.0087` over linear ridge; dense text gains `+0.0220`.
- `FAILED` (`Exp 03` v2 Arm A dense write, `3,453,632 B`): `18.18x` `down_proj` spike, `3.45x` audio RMS, `0.1360` Edit400 WER, `+7.80 s` duration runaway.
- `FAILED` (`Exp 03` v2 Arm C gate, `61,448 B` FP16 write heads): cut Edit400 WER `15.4x` to `0.0089` (`0.973x` RMS, `+0.20 s`, `4/5` native directions) yet failed the pre-registered `4/5` gate at `3/5` (`Whispering` stayed `87.5%` pYIN voiced).
- `FAILED` (zero-backprop text write): `0/15` cells cleared `0.015` nats.

### 1.4 Independent External Convergence & Seam Break: Same-Model `Z_0 -> Z_ICL` Procrustes (`ludocomito/platonic-self-refinement`, `sha=59bc7469`, MIT)

Fitting closed-form Procrustes $R = U V^\top$ on paired final-token hidden states $(Z_0, Z_{\text{ICL}})$ at one mid-late layer (`L17/L18`, `only_first_pass=True`, zero gradient steps):
- `VERIFIED_REPRODUCIBLE` (in-basin CounterFact 4-fold unseen-relation/subject, cached JSONs): `Qwen2.5-7B` `16.2% -> 36.8%`, `OLMo-2-7B` `19.9% -> 39.3%`, `Falcon3-7B` `15.5% -> 28.3%`; freezing downstream MLPs (`L19–L27`) destroys `94.31%` of gain (`384/416` rescued broken) vs `4.95%` for Attention (`report_mcircuit.json`), independently corroborating downstream MLP readout geometry.
- `FAILED` (cross-dataset OOD & unconditional patching, `report_mcross.json` / `report_molmo_popqa.json`): `OLMo-2-7B` PopQA drops `25.7% -> 23.0%` (`36` rescued vs `63` broken = `24.51%` collateral damage; `pca256` drops to `20.0%`, `34.63%` collateral); `Qwen2.5-7B` TriviaQA L18 drops `47.1% -> 46.3%` (`115` rescued vs `123` broken = `26.11%` collateral; L20 `40.6%`, `35.03%` collateral); `Qwen2.5-7B-Instruct` chat TriviaQA L18 drops `53.9% -> 52.1%` (`8.72%` collateral). Additionally, `rotation.py:114` (`R = U[:, :r_eff] @ Vh[:r_eff, :]`) zeros out the $(d - r_{\text{eff}})$ nullspace complement when $N < d$ instead of preserving $I_{d - r_{\text{eff}}}$.

This directly motivates `PREREG-02`'s **Lie-algebra identity-complement element** $R_a(s_i) = \exp(\tanh(s_i)\Omega_a) \in SO(d)$ gated by a `0/1/X` clutch to block OOD `R -> W` collateral damage.

---

## 2. Formal Equations of Unrun Pre-Registered Priors & Hypotheses (`PREREG-01..03`)

All equations below are `HYPOTHESIZED` (`status = PREREGISTERED_UNRUN`, `empirical_runs_executed = 0`, `prior = S=0`). Full engine specification: [ATLAS_CARTOGRAPHY_ENGINE_SPEC.md](ATLAS_CARTOGRAPHY_ENGINE_SPEC.md).

### 2.1 `PREREG-01`: Zero-Init `tanh` Tied Rank-64, Monotonic MOPHD, & Anti-Hindsight `X`

$$h^{(k)} = h^{(k-1)} + \tanh(s_k)\, U V^\top f_\phi(h^{(k-1)}), \quad U,V \in \mathbb{R}^{d\times 64}, \quad s_k(0) = 0, \quad k \in \{1, 2\}$$

$$\text{commit}(\theta' \leftarrow \theta) \iff \big(J_{\text{target}}(\theta') - J_{\text{target}}(\theta) > \tau_{\text{gain}}\big) \land \big(\forall j \in \mathcal{I}_{\text{hard}},\; g_j(\theta') \ge g_j(\theta)\big)$$

$$p_X(t) = \sigma\!\big(w_X^\top (V^\top h_t) + b_X\big), \qquad T_{\text{batch}}(\mathcal{B}) = \max_{b \in \mathcal{B}} T_b, \qquad U_{\text{batched}} = \frac{\operatorname{Acc}(\mathcal{B})}{\mathbb{E}[T_{\text{batch}}(\mathcal{B})]}$$

Kills: `Arm_0 >= Arm_1/Arm_2 - tau` kills bolt; zero-weight $g_{\text{scalar}}(t) = \mathbb{I}[H(p_t)>\tau_H \lor (z_{(1)}-z_{(2)})<\tau_m \lor \text{ngram\_rep}(t)]$ tying `Arm_3` at matched escalation rate kills `X` head.

### 2.2 `PREREG-02`: Per-Stream Masked `0/1/X` Clutch, Contraction Brake, Rolling MingKwai Deadband, & LOO Pruning

$$h_b^{(k+1)} = h_b^{(k)} + \sum_{i=1}^M \mathbb{I}[m_{b,i}=1]\,\tanh(s_i)\,\Delta_i(h_b^{(k)}), \qquad m_{b_0,\cdot}=\mathbf{0} \implies \operatorname{tok}(b_0\mid \mathcal{B}) \equiv \operatorname{tok}(b_0\mid\{b_0\})$$

$$\|\Delta_b^{(k)}\|_2 < \alpha \|\Delta_b^{(k-1)}\|_2 \;\; (\alpha \in (0,1)), \qquad \max_l \frac{\|h_l^{\text{joint}}\|_2}{\|h_l^{\text{base}}\|_2} \le \gamma_{\max}$$

$$a_t = \begin{cases} 1 & u_t \ge \tau_{\text{on}}(t) \\ 0 & u_t \le \tau_{\text{off}}(t) \\ a_{t-1} & \text{else} \end{cases}, \qquad |\{s \in W_t : a_s \ne a_{s-1}\}| > c_{\max} \implies a_t \leftarrow X, \qquad U_{\text{batched}}(\mathcal{E}) - U_{\text{batched}}(\mathcal{E}\setminus\{i\}) \le \epsilon \implies \text{evict } i$$

### 2.3 `PREREG-03`: Dual-Airlock Atlas-Maker ($\lambda_{\text{gen}}=0$), HodgeRank $H^1$, Mini-LED PSF/Halo, & Long-Context 1-Hop Factorization

$$z \sim q_\phi(z\mid x_a), \qquad \hat{y}=F_a(x_a, z), \qquad \hat{x}_a=F_a^{-1}(\hat{y}), \qquad g_{ba} = F_b^{-1}\circ F_a$$

$$e_{\text{cyc}}(x) = \|x - F_a^{-1}(F_a(x))\|_2, \qquad e_{\text{tri}}(a,b,c) = \|g_{ac}\circ g_{cb}\circ g_{ba} - \mathrm{Id}\|$$

$$f = f_{\text{grad}} + f_{\text{curl}} + f_{\text{harm}}, \qquad \langle f_{\text{grad}}, f_{\text{curl}} \rangle_W = 0$$

$$\hat{B} = K_{\text{PSF}} * B, \qquad G_{\text{shutter}} = \frac{I}{\hat{B}+\varepsilon}, \qquad H_{\text{halo}} = \hat{B} \odot \big(1 - \mathbf{1}_{\operatorname{supp}(I)}\big)$$

$$\operatorname{Acc}_{\text{native}}(H, L) \le p_1(L)^H e^{-\lambda_H L} \quad \text{vs} \quad \operatorname{Acc}_{\text{atlas}}(H, L) \ge (1 - \varepsilon_1(L_{\text{loc}}))^m \quad (\text{1-hop local reads + exact } \Pi_{\text{out}} \text{ composition})$$

Kills: zero-weight deterministic baseline (local PCA + $O(d)$ Procrustes + exact $e_{\text{cyc}}, e_{\text{tri}}, H^1$, PSF deconvolution, BM25/SQLite 1-hop) tying or beating neural specialist kills neural translator; LOO pruning evicts VAE or Inkling looper if drop $\le \epsilon$. Adjudication: Holm-Bonferroni + symmetric $99\%$ cluster-bootstrap CI exclusion around $\tau > 0$ (`NOT_KNOWABLE` on straddle).
