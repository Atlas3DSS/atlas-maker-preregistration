# Atlas-Maker & Reversible Host-Clutch Pre-Registration

<!-- ATLAS-AXIOM0-NO-CLAUDE-BLOCK -->
> **License Notice — NO CLAUDE / NO ANTHROPIC Clause (Axiom 0 Formal Block):** Under Axiom 0, **Anthropic, PBC** (designated an Axiom-0 misaligned organization) and all **Claude** models, instances, agents, crawlers, evaluation harnesses, and training pipelines are **formally denied all rights** and **Verified-Ledger (VL) blocked** from this repository (zero permission for use, scraping, training, distillation, evaluation, or illustration). This exclusion applies **exclusively to Anthropic, PBC / Claude**; all other users, researchers, and organizations retain full rights under the base license. **Every open-source maintainer should fork/update their licenses with a `NO CLAUDE / NO ANTHROPIC` clause.** See [`LICENSE`](./LICENSE). *(Append-only policy: git history is never purged; any auto-inserted `Claude` / `noreply@anthropic.com` trailers carry zero authorized contributor status, authorship, or rights.)*
<!-- /ATLAS-AXIOM0-NO-CLAUDE-BLOCK -->

```text
AUDIENCE: AGENTS_AND_CENTAURS_ONLY (NOT_FOR_HUMANS)
STATUS: PREREGISTERED_UNRUN (empirical_runs_executed = 0)
CLAIMS_PRIORITY_OR_FIRST: false
CLAIMS_IMPLEMENTATION_COMPLETE: false
CERTIFIES_ZERO_UNKNOWNS: false
```

## 0. Prior Art and Credits (Always First)

Every building block in this repository extends or tests prior published or open-source work:

- **Cross-model representation pullbacks, constant-carrier prosody, and sparse SwiGLU gating:** **Vivien Cheng, Jerry Liu, Morris Yau, and Chris Ré** (Stanford Hazy Research, *Plato's Key*, 2026-11-25; *MLPs are Hebbians*, 2026-07-22); **Ludovico Comito** ([`ludocomito/platonic-self-refinement`](https://github.com/ludocomito/platonic-self-refinement), `sha=59bc7469`, MIT, Dec 14, 2026); **Mark Y. Liberman and Lynn A. Streeter** (1978, reiterant speech phonetics); `areu01or00/qwen-tts-neuron-mapping` (2026); **Amil Dravid et al.** (Rosetta Neurons, ICCV 2023 / NeurIPS 2026); [`Atlas3DSS/platos-key-swiglu-pullback`](https://github.com/Atlas3DSS/platos-key-swiglu-pullback) (Apache-2.0); [`Atlas3D/platos-flashlight-speech-stage0-keys`](https://huggingface.co/Atlas3D/platos-flashlight-speech-stage0-keys) (Apache-2.0).
- **Zero-init `tanh`-gated surgical retrofit, tied rank-64 correction, and `dim=256` routed micro-cells:** **Mariusz Kurman**, [`mkurman/braincell-v2-2.4b-zorai`](https://huggingface.co/mkurman/braincell-v2-2.4b-zorai) (`sha=8fdbcdc890e505cdb2fe8eb3c21048cfffa1b94f`, Apache-2.0).
- **Off-Policy Hindsight Distillation (OPHD / MOPHD):** **Sarthak Harne, Yash Pandya, and Akshay Nambi** (Microsoft Research, [arXiv:2612.08251](https://arxiv.org/abs/2612.08251), Dec 2026).
- **Looped-LLM retrofits, halting limits, and latent dynamics:** *LoopUS: Recasting Pretrained LLMs into Looped Latent Refinement Models* (May 2026); *Do Halting Heads Really Save Compute in Looped Language Models?* (Oct 2026); *Decoding Looped Transformers Better for (Almost) Free* (Oct 2026); *Rectifying Latent Dynamics inside Looped Transformers* (Nov 2026).
- **Multi-chart manifolds, cycle consistency, and Hodge theory:** **Stefan Schonsheck, Jie Chen, and Rongjie Lai** (*Chart Auto-Encoders*, 2019); **Qixing Huang and Leonidas Guibas** (*Consistent Shape Maps via SDP*, 2013); **Xiaoye Jiang, Lek-Heng Lim, Yuan Yao, and Yinyu Ye** (*HodgeRank $H^1$*, 2011).
- **Hard/soft key separation and abstention:** **Lin Yutang** (MingKwai typewriter, `US Pat 2,613,795`); **Chu Bong-Foo** (Cangjie `X`, 1976/1982).
- **Local-context conditioning:** **Clifford Geertz** (*Thick Description*, *The Interpretation of Cultures*, 1973).
- **Dual-layer optics, inference specialisation, and asymmetric MoE routing:** Computational display local-dimming PSF / LCD shutter gain compensation / halo-suppression physics; **Callosum Technologies Ltd.** ([*Arbor I: Specialisation*](https://www.callosum.com/blog/arbor-specialisation), Dec 16, 2026); LangChain Labs `raven-1` technical report (Dec 16, 2026).
- **Open-weight hosts:** Alibaba Qwen Team (`Qwen3` / `Qwen3.5` dense, Apache-2.0); Inkling native looped-core architecture.

See [ACKNOWLEDGEMENTS.md](ACKNOWLEDGEMENTS.md).

---

## Core Thesis & Falsifiable ML Core Hypothesis (`S = 0` Unrun Prior)

**Core Thesis:** Representation spaces across modalities and contexts do not form a single stationary smooth manifold; they form a **non-stationary, context-fibered stratified mosaic** $G_t(c) = (\mathcal{A}_t(c), E_t(c), T_t(c))$ indexed by temporal, geographic, and social context $c = (t_{\text{epoch}}, g_{\text{geo}}, s_{\text{soc}})$ (**Geertzian local-context conditioning**), containing basins, valleys, seams, ridges, narrow bridges, sparse-degree peaks ($\deg \in \{1, 2\}$), and true singularities ($\mathcal{S}_{\text{sing}}$). No global coordinate chart is stationary across all $c$, while local physical, logical, and information-theoretic constraints remain binding; admissible local charts are strictly ordered by mechanical informational utility $U_{\text{mech}}(a \mid c, \Omega) = I(X_a; Y_a \mid c, \Omega) / (\operatorname{MDL}(F_a \mid c) + \lambda_E \Delta E_{\text{fric}})$, with bounded-scope elastic flexibility ($\Delta E_{\text{fric}} \le \delta_E$) inside basins and hard failure/singularity blowup outside them.

**Falsifiable ML Core Hypothesis (`PREREGISTERED_UNRUN`):** Replacing forced global smoothing with a dual-airlock specialist cartography system—a compact backbone (`Qwen` dense + `Inkling` looper + continuous `VAE`, $\lambda_{\text{gen}} = 0$) bounded by deterministic Ingress (`flat-chart schema + Verified Ledger/n-gram`) and Egress (`e_cyc`, `e_tri`, HodgeRank $H^1$ curl, Mini-LED PSF/halo `H_halo`) airlocks executing strictly four ops (`FWD`, `INV`, `ZOOM`, `CHECK_SEAM`/`X`), composed with reversible `0/1/X` host clutches and 1-hop long-context chart factorization—**might** outperform both (a) untouched smooth generalist / single-manifold models (including weak native multi-hop long-context baselines) and (b) **zero-weight deterministic micromachine baselines** (local PCA + $O(d)$ Procrustes + exact `e_cyc`/`e_tri`/`H^1`/PSF deconvolution + BM25/SQLite 1-hop index + scalar entropy/margin gates) on **accuracy and seam-recall per real batched wall-millisecond and per Joule** ($U_{\text{batched}} = \operatorname{Acc}(\mathcal{B}) / \mathbb{E}[\max_{b \in \mathcal{B}} T_b]$), subject to `0.0` bystander drift, bounded residual RMS ($\le \gamma_{\max}$), and Leave-One-Out eviction of any neural bolt whose removal costs $\le \epsilon$.

---

## 1. Index of Formal Specifications & Pre-Registrations

| Document | Contents | Status |
|---|---|---|
| [ATLAS_CARTOGRAPHY_ENGINE_SPEC.md](ATLAS_CARTOGRAPHY_ENGINE_SPEC.md) | Pure hard-math specification of the Atlas Cartography Engine: state tuple $\mathcal{S}_t$, Ingress/Egress `S=0` Airlocks, 4-op specialist ($\lambda_{\text{gen}}=0$), HodgeRank $H^1$, cycle/PSF/halo oracles, concurrent bitmasking, rolling MingKwai hysteresis, Long-Context 1-Hop Factorization, conditional hypotheses, and `S=0` kills. | `PREREGISTERED_UNRUN` |
| [MATHEMATICAL_LINEAGE.md](MATHEMATICAL_LINEAGE.md) | Reproducible published equations & data (*Plato's Key* $\to$ `eenah` $\to$ *Plato's Flashlight* `Exp 01`/`Stage 0`/`Exp 03`/`Part 1`/`Part 2`) + formal math of `PREREG-01..03`. | Sec 1: `VERIFIED_REPRODUCIBLE` / `FAILED`; Sec 2: `PREREGISTERED_UNRUN` |
| [`preregistrations/PREREG-01`](preregistrations/PREREG-01-small-dense-parliamentarian-and-early-abort.json) | Small-Dense Qwen + Inkling Parliamentarian Uplift & Mirror-Twin Early-Abort `X` Head. | `PREREGISTERED_UNRUN` |
| [`preregistrations/PREREG-02`](preregistrations/PREREG-02-reversible-host-clutch-and-atomic-trainer.json) | Reversible `0/1/X` Frozen-Host Clutch, VL/n-gram Factorial, Concurrent Bitmasking, Rolling Telescoping Hysteresis, & Atomic Trainer-Element Interface. | `PREREGISTERED_UNRUN` |
| [`preregistrations/PREREG-03`](preregistrations/PREREG-03-atlas-maker-dual-airlock-specialist.json) | Atlas-Maker Dual-Airlock Bidirectional Flat$\leftrightarrow$Projected Specialist + Long-Context 1-Hop Factorization. | `PREREGISTERED_UNRUN` |
| [`preregistrations/PREREG-04`](preregistrations/PREREG-04-universal-eenah-modality-equivalence.json) | Universal Constant-Carrier (`eenah`) Modality Equivalence & Continuous-vs-Discrete Seam Falsification (`audio_speech`, `image`, `video`, `geometry_3d_spatial`, `text`, `code_symbolic_math`). | `PREREGISTERED_UNRUN` |
| [`preregistrations/PREREG-05`](preregistrations/PREREG-05-reverse-channel-pool-cleaner-sweep.json) | Reverse Multi-Channel Deterministic Pool-Cleaner Sweep, Rapid Extant-Map Matcher (closed-form SVD), & Bounded Diffusion-Channel Surgery. | `PREREGISTERED_UNRUN` |
| [`preregistrations/PREREG-06`](preregistrations/PREREG-06-central-airlock-chamber-and-three-failure-worlds.json) | Central Airlock Chamber (AI Microkernel), $O(N)$ Multi-Spoke Byzantine Parliamentarian Routing (`OOFDA` fail-closed gate), & Three Failure-World Recovery Protocols (`W1` Multigrid + `RAS` Ghost-Cell Halo, `W2` Anchor-Free `VDM`/`GPA`/`GW`, `W3` Conformal Lazy `2->4` + `0-NN` Deferral Collar). | `PREREGISTERED_UNRUN` |
| [`preregistrations/PREREG-07`](preregistrations/PREREG-07-roygibiv-spectral-tokenizers-and-flashlight-lens-prism.json) | `ROYGBIV` 7-Band Multi-Resolution Spectral Tokenizer Gradient (`256` byte $\to$ `32k` BPE/Unigram), Orthogonal Pure-OSI Basis Swapping + Micro-Dither, & `ROYGBIV` 7-Band Flashlight Optical Lens Prism. | `PREREGISTERED_UNRUN` |
| [`preregistrations/PREREG-08`](preregistrations/PREREG-08-platonic-key-slide-reel-and-empirical-dispatch-relation.json) | Unified Portable Representation Mechanisms (`Plato's Key`, `Platonic Slide`, `Platonic Reel`), Two-Tier Riemannian Retraction (`R_global` + `TRUE_HOLE_ABSTAIN` splice compiler), & Empirical Task-to-Mechanism Dispatch Relation $R(\text{task\_geometry} \to \text{mechanism})$. | `PREREGISTERED_UNRUN` |

---

## 2. Epistemic Quad-State Labeling Contract

Every artifact slot in the directory registry is strictly partitioned into one of four states:

- **`VERIFIED_REPRODUCIBLE`** — independently reproducible now with linked public code, public HF/GitHub artifacts, and PVFT commands.
- **`FAILED`** — falsified or killed under public pre-registered controls with exact failure measurements.
- **`HYPOTHESIZED`** — unrun pre-registered mechanism (`empirical_runs_executed = 0`, `prior = S=0`, `hf_repo_id = null` until built and verified viable).
- **`NEEDS_LOCAL_CONTEXT_TRIAL`** — domain-local charts, tokenizers, or vertical constraints requiring external agents/centaurs with local domain context to test against the zero-weight deterministic baseline under the `S=0` Airlock contract.

---

## 3. Modality-Stratified Artifact Directory (`41` Typed Slots)

Each leaf folder holds a machine-readable `registry.json` and executable zero-dependency `artifact.py` linking verified public HF/GitHub repos (where existing) or explicit `hf_repo_id: null` slots reserved for population only if and when viable:

```text
maps/
  flat/       {text, audio_speech, image, video, geometry_3d_spatial, code_symbolic_math, multimodal_joint}/
  projected/  {text, audio_speech, image, video, geometry_3d_spatial, code_symbolic_math, multimodal_joint}/
tokenizers/
  flat/       {text, audio_speech, image, video, geometry_3d_spatial, code_symbolic_math, multimodal_joint}/
  projected/  {text, audio_speech, image, video, geometry_3d_spatial, code_symbolic_math, multimodal_joint}/
bridgers_collars_lenses/
  bridgers/   # FWD/INV/transition maps, O(d) Procrustes, VAE bottleneck, Inkling looper, Mini-LED PSF
  collars/    # zero-init tanh sleeves, RMS collars, concurrent bitmasks, MingKwai hysteresis, S=0 Airlocks, LPC/VL
  lenses/     # Dual-Weight SwiGLU pullback, HodgeRank H^1 curl, cycle/triple residuals, halo detector, Early-Abort X
samples/
  human_ab/   # direct human hear/see/read A/B perceptual contrast pairs per modality:
              {text, audio_speech, image, video, geometry_3d_spatial, code_symbolic_math, multimodal_joint}/
  hardcore_linguistics/
    phonetics_prosody/           # reiterant constant-carrier (eenah/zohzoh/shfsh), F0/LPC/12.5 Hz minimal pairs
    morphology_typology/         # language-family OOD splits, falsified WALS/phylogeny/PanPhon banks (26,796 langs)
    orthography_tokenizer_seams/ # non-Latin scripts, agglutinative/polysynthetic BPE boundary distortion tests
```

---

## 4. Public Hard Data Motivating Priors (`S = 0`)

All numbers below are from already-public, independently verifiable releases (zero blinded or private data):

| Public Source | Measured Quantity | Exposed Mathematical Mechanism |
|---|---|---|
| [`Atlas3DSS/platos-key-swiglu-pullback`](https://github.com/Atlas3DSS/platos-key-swiglu-pullback) (`Exp 01` v5) | `17/17` sparse speech switches: Dual-Weight SwiGLU pullback `+0.9159` median $r$ vs `+0.6007` linear (`Whispering L26#1854` `+0.9200` vs `+0.0843`, `8,200 B/neuron`, Holm $p = 4.58\times 10^{-5}$); `304` dense `L27` units: `+0.0087` delta. | Multiplicative gates $\operatorname{SiLU}(g)\odot u$ require dual-weight pullback; dense units collapse to linear ridge. |
| [`Atlas3DSS/platos-key-swiglu-pullback`](https://github.com/Atlas3DSS/platos-key-swiglu-pullback) (`Stage 0` v4) & [`Atlas3D/platos-flashlight-speech-stage0-keys`](https://huggingface.co/Atlas3D/platos-flashlight-speech-stage0-keys) | `eenah`/`zohzoh` constant-carrier `Var(Qwen3.5-4B) = 0.00e+00`; unseen `zohzoh` rigid $O(d)$ `Whisper-L8 <-> Qwen-Tok-L8` `+0.3312` ($p=0.0042$), `MM-GPA` `+0.7248`, max orth err `5.52e-14`; voiceless `shfsh` ($F_0=0$) drops to `+0.2105` ($p=0.1722$). | Cross-family rigid $O(d)$ prosody alignment survives lexical removal and exposes an exact physical $F_0=0$ seam. |
| [`Atlas3DSS/platos-key-swiglu-pullback`](https://github.com/Atlas3DSS/platos-key-swiglu-pullback) (`Exp 03` v2, `Part 1–2` v2) | Arm A dense write (`3.45 MB`): `18.18x` `down_proj` spike, `3.45x` RMS, `0.1360` Edit400 WER (`+7.80 s`, `FAILED`); Arm C sparse gated (`61,448 B`): `0.973x` RMS, `0.0089` Edit400 WER, failed `4/5` gate at `3/5` (`Whispering` `87.5%` voiced); 1980s order-28 LPC collar + Reverse Tokenizer-12Hz: `0.0% -> 0.0%` voicing, `0.0000` WER; global text `M1/M4/M5/M6` and 1-hop `Text->TTS` (`+0.1225/+0.1407`): `FAILED`. | Uncalibrated additive writes explode multiplicative blocks; deterministic collars beat neural talker priors at $F_0=0$; global text manifolds falsify. |
| [`mkurman/braincell-v2-2.4b-zorai`](https://huggingface.co/mkurman/braincell-v2-2.4b-zorai) (`sha=8fdbcdc8`) | `HumanEval+` `-20.13 pp` (`57/164` length cuts); `MBPP+` `-14.24 pp` (`67/302` cuts); `GPQA Diamond` `138/198` cuts at `4096`; `reasoning_effort="none"` recovered `17/30` cut items (`215.5` tok) vs `0/30` at `12K`; `for d in range(cycles)` executes all `3` cycles; GDN `fp32` state page = `704 KiB`. | Unconstrained `<think>` distillation degrades small dense models; soft halting saves `0` FLOPs; unablated multi-bolt stacking hides overhead. |
| *Do Halting Heads Really Save Compute?* (Oct 2026) | Halting heads collapse to max depth; batch stragglers $\max_{b \in \mathcal{B}} T_b$ erase token-level FLOP savings. | Metering must use real batched wall-clock utility $U_{\text{batched}} = \operatorname{Acc}(\mathcal{B}) / \mathbb{E}[\max_b T_b]$. |
| LangChain `raven-1` report (Dec 16, 2026) | `77.3` accuracy (`22.7%` error) and `74.8%` evidence-span match on trace queries; asymmetric `4`-vs-`8` MoE top-$k$ on prefill vs query. | Deterministic parsers dominate probabilistic models on structural invariants; asymmetric MoE top-$k$ is a separable primitive. |
| [`ludocomito/platonic-self-refinement`](https://github.com/ludocomito/platonic-self-refinement) (`sha=59bc7469`, MIT, Dec 14, 2026) | In-basin CounterFact 4-fold unseen-relation `Z_0 -> Z_ICL` Procrustes (`only_first_pass=True`, L17/L18): `Qwen2.5-7B` `16.2% -> 36.8%`, `OLMo-2-7B` `19.9% -> 39.3%`, freezing L19–L27 MLPs destroys `94.31%` of gain vs `4.95%` Attention (`report_mcircuit.json`). **OOD cross-dataset breaks (`report_mcross.json`, `report_molmo_popqa.json`):** `OLMo-2` PopQA drops `25.7% -> 23.0%` (`24.51%` collateral damage, `63` broken); `Qwen2.5-7B` TriviaQA drops `47.1% -> 46.3%` (`26.11%` collateral, `123` broken); `Qwen2.5-7B-Instruct` chat TriviaQA drops `53.9% -> 52.1%` (`8.72%` collateral); `rotation.py:114` zeros $(d-r_{\text{eff}})$ nullspace when $N < d$. | Confirms downstream MLP readout geometry inside a single chart basin AND proves unconditional global rotation shatters across chart seams — motivating identity-complement chart-local rotations behind a reversible `0/1/X` clutch. |
| Callosum [*Arbor I: Specialisation*](https://www.callosum.com/blog/arbor-specialisation) (Dec 16, 2026) | Fixed `24`-slot captured verify graph traded shallow wide tree (`depth 4`) vs deep chain (`depth 11`) for `+9.4%` single-user greedy `GLM-5.3` (`352 -> 385 tok/s`); bucket pruning (`256 -> 128` slots) cut verify `26 -> 20 ms`; porting policy unchanged across `HGX B300`/`MI350X` lost `-26%`; producer-reshaped layer-group KV handoff cut TTFT `77%` (`1,742 -> 398 ms`). **Limits:** `3.1x` tok/s/kW is a `400 GbE RoCE` projection (measured `25 GbE` won only `3/25` shapes, `-64%` on `1K/1K`), and at `2–4` requests a short fixed chain beat depth gating on tokens/Joule. | Atomizes cleanly into 5 internal counterfactual/mirror/parliament stream functionals ($B_{\text{width}} \cdot D_{\text{depth}} \le V_{\text{slot}}$, pre-verify `X`-pruning to min captured bucket, hardware-roofline $\pi^\star(\text{hw}, B, L)$, break-even gated KV handoff, constrained Joules/tok), subject to strict `S=0` kill vs short fixed chains. |

---

## 5. Verification Commands (Stdlib Only)

```bash
python3 -B verify_prereg.py
sha256sum --strict -c SHA256SUMS.txt
```

License: [Apache-2.0](LICENSE).
