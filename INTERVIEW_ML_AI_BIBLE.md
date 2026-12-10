# YASH MATHUR — ML & AI INTERVIEW BIBLE
### Magma / FAANG / Amazon-ML / Top-Tier Bar — Study This Until Nothing Surprises You

**Goal:** One file for Machine Learning + AI concepts asked in serious interviews.  
If you study this end-to-end and can teach each section out loud, you should not freeze on Magma / FAANG / Amazon ML Summer School / SDE+ML / Applied Scientist screening rounds.

**Companion files (projects + resume):**
- `INTERVIEW_MASTER_GUIDE.md` — your resume/projects
- `INTERVIEW_FINSIGHT.md` — RAG project depth
- Tata `INTERVIEW_PREP_GUIDE.md` — predictive maintenance depth

**How to use:**
1. First pass: read Parts A–D (math + classical ML + metrics) — 70% of ML interviews live here
2. Second pass: Parts E–G (DL + NLP/LLM/RAG) — AI roles
3. Third pass: Parts H–J (system design + coding + 150 Q&A) — senior signal
4. Every formula: rewrite from memory + explain in one sentence + give an example from Tata/FinSight when possible

---

# TABLE OF CONTENTS

**PART A — Interview Game Plan**  
**PART B — Math for ML** (Linear Algebra, Probability, Stats, Calculus)  
**PART C — ML Foundations** (Learning types, bias-variance, pipeline)  
**PART D — Classical Algorithms** (LR → SVM → Trees → Boosting → Clustering → Dimensionality)  
**PART E — Metrics, Validation, Imbalance**  
**PART F — Deep Learning**  
**PART G — NLP, Transformers, LLMs, Embeddings, RAG, Agents**  
**PART H — ML System Design & MLOps**  
**PART I — Coding Patterns for ML Interviews**  
**PART J — 150+ Interview Q&A Rapid Fire**  
**PART K — Formula & Cheat Sheets**  
**PART L — 14-Day Study Plan**

---

# PART A — INTERVIEW GAME PLAN

## A1. What Magma / FAANG-style ML interviews actually test

| Round type | What they want | How you win |
|------------|----------------|-------------|
| ML fundamentals | Definitions + *why* + trade-offs | Speak in trade-offs, not buzzwords |
| Math/stats | Derive or reason about formulas | Know intuition > memorizing only |
| Coding | Clean Python + DSA + sklearn-style logic | Narrate complexity |
| Case / applied | Design a model for a business problem | Metrics tied to business cost |
| LLM / GenAI | RAG, embeddings, eval, failure modes | Grounding, latency, cost, safety |
| Behavioral | Ownership, debugging, impact | STAR + your real projects |

## A2. Universal answer template (use always)

> **Definition → Intuition → Math (if needed) → When to use → When NOT to use → Failure modes → How I’d evaluate → Link to my project**

Example (Logistic Regression):
> “Logistic regression models P(y=1|x) with a sigmoid of a linear score. Intuition: draw a linear decision boundary in probability space. Use for baselines and interpretable tabular classification. Don’t use when features interact heavily nonlinearly — then trees/boosting win, like in my Tata Power project where XGBoost beat LR on F1.”

## A3. Your project anchors (use as examples)

| Concept | Anchor project |
|---------|----------------|
| Imbalanced classification, F1, AUC, XGBoost | Tata Power / AI4I |
| RAG, embeddings, chunking, citations | FinSight |
| LLM workflows, structured extraction | Pramana15 |
| End-to-end ML productization | Tata dashboard |
| Classical vs generative AI | Contrast Tata (tabular ML) vs FinSight (LLM+RAG) |

---

# PART B — MATH FOR ML

## B1. Linear Algebra (must-know)

### Vectors & matrices
- Vector \(\mathbf{x} \in \mathbb{R}^n\): list of numbers (a feature row)
- Matrix \(A \in \mathbb{R}^{m \times n}\): dataset often \(X\) with \(m\) samples, \(n\) features
- Dot product: \(\mathbf{a}\cdot\mathbf{b} = \sum_i a_i b_i = \|\mathbf{a}\|\|\mathbf{b}\|\cos\theta\)
- **Interview use:** cosine similarity for embeddings = normalized dot product

### Norms
- L2 (Euclidean): \(\|\mathbf{x}\|_2 = \sqrt{\sum x_i^2}\)
- L1: \(\|\mathbf{x}\|_1 = \sum |x_i|\)
- **Regularization:** L2 → Ridge (shrink weights); L1 → Lasso (sparsity)

### Matrix multiply intuition
\((AB)_{ik} = \sum_j A_{ij}B_{jk}\)  
Neural nets = stacked matrix multiplies + nonlinearities.

### Eigenvalues / PCA intuition
PCA finds directions of maximum variance (eigenvectors of covariance).  
Used for dimensionality reduction / visualization / noise reduction.

### Rank, singularity (light)
If features are perfectly collinear, matrix is singular → OLS unstable → need regularization / drop features.

**Must-say line:**  
> “Embeddings live in high-dimensional vector space; similarity search is geometry.”

---

## B2. Probability (must-know)

### Basics
- \(P(A|B) = P(A\cap B)/P(B)\)
- Bayes: \(P(H|E) = P(E|H)P(H)/P(E)\)
- Independence: \(P(A,B)=P(A)P(B)\)

### Distributions you should name
| Dist | When it appears |
|------|-----------------|
| Bernoulli | Binary outcome (fail/not fail) |
| Binomial | Count of successes in n trials |
| Gaussian/Normal | Noise models, many CLT approximations |
| Categorical / Multinomial | Multi-class |
| Poisson | Counts (events per time) |

### Expectation & Variance
- \(\mathbb{E}[X] = \sum x p(x)\)
- \(\mathrm{Var}(X)=\mathbb{E}[(X-\mu)^2]=\mathbb{E}[X^2]-\mu^2\)
- Bias-variance decomposition lives here

### Likelihood vs probability
- Probability: params fixed, data random
- Likelihood: data fixed, params vary — MLE maximizes likelihood of observing data

### MLE intuition
Choose parameters that make the observed data most probable.  
Logistic regression / many models = MLE (often with regularization = MAP).

### Softmax
For multi-class logits \(z_i\):
\[
P(y=i) = \frac{e^{z_i}}{\sum_j e^{z_j}}
\]

---

## B3. Statistics for interviews

### Population vs sample
We estimate population parameters from samples → uncertainty → confidence intervals / hypothesis tests (light level usually enough).

### Mean, median, mode
Median robust to outliers; mean is not.

### Correlation vs causation
Correlation \(\neq\) causation. Confounders exist. In ML: correlated features can be predictive without causal story — still useful for prediction, careful for decisions/interventions.

### Train/test contamination
If test info leaks into training (scaling on full data, time travel features), metrics lie.

### p-values (light)
Probability of data as extreme as observed under null. Interviews rarely force deep stats, but know: low p-value ≠ practical importance.

### A/B testing intuition
Compare variants with statistical rigor; ML products often need online evaluation beyond offline AUC.

---

## B4. Calculus for ML (practical)

### Derivatives
Gradient \(\nabla_\theta L\) = direction of steepest ascent of loss.  
Gradient descent: \(\theta \leftarrow \theta - \eta \nabla_\theta L\)

### Chain rule
Backprop = chain rule through layers.

### Convex vs non-convex
- Convex (e.g., LR with log-loss + L2): unique minimum, nicer optimization
- Deep nets: non-convex; many local minima/saddle points; still works empirically

### Learning rate \(\eta\)
Too high → diverge; too low → slow. Schedules: step decay, cosine, warmup (Transformers).

---

## B5. Information theory (LLM interviews love this)

### Entropy
Uncertainty of distribution: \(H(p)=-\sum p\log p\)

### Cross-entropy loss
\[
L = -\sum_c y_c \log \hat{y}_c
\]
For binary: \(L = -[y\log\hat{y}+(1-y)\log(1-\hat{y})]\)  
This is the standard classification loss (logistic / neural nets).

### KL divergence
\(D_{KL}(p\|q)=\sum p\log(p/q)\) — how q differs from p. Appears in VAEs, RLHF discussions at high level.

### Perplexity
\(\mathrm{PPL} = e^{H}\) — how “surprised” a language model is; lower often better for LM quality (not the only metric).

---

# PART C — ML FOUNDATIONS

## C1. What is Machine Learning?

> Algorithms that improve performance \(P\) on task \(T\) with experience \(E\) (Mitchell).

**Types:**
| Type | Label? | Examples |
|------|--------|----------|
| Supervised | Yes | Classification, regression |
| Unsupervised | No | Clustering, PCA, anomaly (sometimes) |
| Semi-supervised | Few labels | Pseudo-labeling |
| Self-supervised | Labels from data itself | Masked language modeling, contrastive |
| Reinforcement | Rewards | RLHF, games, control |

## C2. The standard supervised pipeline

```
Problem framing → Data collection → EDA → Clean/FE → Split →
Train models → Tune → Evaluate → Error analysis → Deploy → Monitor
```

**Never skip:** problem framing (what decision?) + metric choice (what error is costly?).

## C3. Bias–Variance Trade-off (CORE)

For expected test error:
\[
\mathbb{E}[(y-\hat{f})^2] = \mathrm{Bias}^2 + \mathrm{Variance} + \mathrm{Irreducible\ noise}
\]

| | High Bias | High Variance |
|--|-----------|---------------|
| Symptom | Underfit | Overfit |
| Train error | High | Low |
| Test error | High | High |
| Fix | More complex model, better features | More data, regularization, simpler model, dropout |

**Interview line:**  
> “I diagnose under/overfit by comparing train vs validation curves, then regularize or enrich features accordingly.”

## C4. Underfitting vs Overfitting — detection

- Large gap train≪val error → overfit
- Both errors high → underfit or bad features/label noise
- Learning curves: more data helps high-variance models

## C5. Regularization zoo

| Method | Idea |
|--------|------|
| L2 / Ridge | Penalize large weights \(\lambda\|\mathbf{w}\|_2^2\) |
| L1 / Lasso | Encourage zeros \(\lambda\|\mathbf{w}\|_1\) |
| Elastic Net | L1+L2 |
| Dropout | Randomly zero activations (DL) |
| Early stopping | Stop when val loss worsens |
| Data augmentation | Effective dataset size ↑ |
| Ensemble | Reduce variance |

## C6. Parametric vs non-parametric
- Parametric: fixed parameter count (LR, linear SVM)
- Non-parametric: capacity grows with data (kNN, decision trees unconstrained)

## C7. Discriminative vs generative
- Discriminative: model \(P(y|x)\) or decision boundary (LR, SVM, most NNs)
- Generative: model \(P(x,y)\) or \(P(x|y)\) (Naive Bayes, GANs, diffusion at high level)

## C8. Online vs batch vs mini-batch learning
- Batch: full dataset gradient
- SGD: one example
- Mini-batch: practical default (stable + efficient)

---

# PART D — CLASSICAL ALGORITHMS (MASTER THESE)

## D1. Linear Regression

**Model:** \(\hat{y} = \mathbf{w}^\top\mathbf{x}+b\)  
**Loss:** MSE \(\frac{1}{n}\sum (y_i-\hat{y}_i)^2\)  
**Closed form:** \(\mathbf{w}=(X^\top X)^{-1}X^\top y\) (when invertible)  
**Assumptions (ideal):** linearity, independent errors, homoscedasticity, little multicollinearity  

**Interview Q:** Why regularize? → multicollinearity / overfitting / ill-conditioned \(X^\top X\).

---

## D2. Logistic Regression (BINARY CLASSIFICATION KING BASELINE)

**Model:**
\[
P(y=1|x)=\sigma(\mathbf{w}^\top x+b)=\frac{1}{1+e^{-(\mathbf{w}^\top x+b)}}
\]

**Loss:** Binary cross-entropy / log-loss  
**Optimization:** Gradient descent / second-order methods (not OLS closed form for classification)

**Pros:** Fast, calibrated-ish probabilities (with care), interpretable coeffs, great baseline  
**Cons:** Linear decision boundary in feature space (unless you engineer features)

**Your Tata story:** LR got high recall but terrible precision (alarm spam) → not production choice alone.

**Multiclass:** One-vs-Rest or Softmax (multinomial logistic).

---

## D3. Naive Bayes

**Idea:** Assume features independent given class:
\[
P(y|x)\propto P(y)\prod_i P(x_i|y)
\]
**Variants:** GaussianNB, MultinomialNB (text), BernoulliNB  
**Pros:** Fast, works with small data, strong text baseline historically  
**Cons:** Independence assumption often wrong (still can work)

---

## D4. k-Nearest Neighbors (kNN)

**Idea:** Predict from majority/average of k closest training points  
**Distance:** usually Euclidean; for text sometimes cosine  
**Pros:** Simple, non-parametric  
**Cons:** Slow at inference (scan data), curse of dimensionality, needs scaling  

**Hyperparam:** k — small k high variance; large k high bias.

---

## D5. Support Vector Machine (SVM)

**Idea:** Max-margin separator. Soft margin allows violations with hinge loss.  
**Kernel trick:** Implicit map to higher dim (RBF, polynomial) without computing φ(x) explicitly.

**Hinge loss:** \(\max(0, 1 - y\cdot f(x))\) with \(y\in\{-1,+1\}\)

**Pros:** Strong on medium data, kernels for nonlinearity  
**Cons:** Scaling issues on huge data; less convenient probabilities; kernel+big data costly  

**vs Logistic:** SVM margin focus; LR probabilistic + log-loss.

---

## D6. Decision Trees

**Idea:** Recursive binary splits maximizing purity (Gini / Entropy information gain)

**Gini:** \(1-\sum_c p_c^2\)  
**Entropy:** \(-\sum_c p_c\log p_c\)

**Pros:** Interpretable, handles nonlinearity & mixed types, little scaling needed  
**Cons:** High variance, overfit easily  

**Hyperparams:** max_depth, min_samples_leaf, max_features  

**Your Tata:** DT better than LR F1 but still behind RF/XGB.

---

## D7. Random Forest (Bagging)

**Idea:** Bootstrap samples + random feature subsets → many trees → average/vote  

**Why it works:** Trees overfit differently; averaging reduces variance.

**Pros:** Strong default tabular model, feature importance, robust  
**Cons:** Less interpretable than one tree; larger models  

**Hyperparams:** n_estimators, max_depth, max_features  

---

## D8. Gradient Boosting & XGBoost / LightGBM / CatBoost (MUST MASTER)

### Boosting intuition
Build models **sequentially**. Each new model fits residuals / gradients of loss of the ensemble so far.

### Gradient Boosting Machine (GBM)
At step \(t\), fit tree \(h_t\) to negative gradient of loss (pseudo-residuals), then:
\[
F_t(x)=F_{t-1}(x)+\eta h_t(x)
\]

### XGBoost specifics (interview gold)
- Second-order approximation of loss (grad + hess)
- Regularization on leaf weights / tree complexity
- Column subsampling, shrinkage (learning_rate)
- Handles missing values (learned default directions)
- Parallelized tree construction tricks
- `scale_pos_weight` for imbalance ≈ \(N_-/N_+\)

**Your numbers (memorize):** Acc 0.9815, Prec 0.7183, Rec 0.7500, F1 0.7338, AUC 0.9712

### LightGBM
Leaf-wise growth, histogram bins → faster on large data.

### CatBoost
Ordered boosting, great categorical handling.

**When boosting > RF:** Often on structured/tabular competitions & industrial data.  
**When RF might be enough:** Simpler, fewer tuning pitfalls, strong baseline.

**Stop overfitting boosting:** lower learning_rate, fewer trees / early stop on val, shallower trees, subsample rows/cols, regularization.

---

## D9. Clustering (Unsupervised)

### k-Means
Minimize within-cluster variance. Needs k. Assumes spherical clusters. Sensitive to init/scale.

**Algorithm:** assign nearest centroid → recompute means → repeat.

### Hierarchical
Dendrogram; no k initially; agglomerative common.

### DBSCAN
Density-based; finds arbitrary shapes; marks noise; needs ε, minPts; struggles with varying density.

**Eval:** silhouette score, domain inspection (labels may not exist).

---

## D10. Dimensionality Reduction

### PCA
Linear projection maximizing variance; components orthogonal.  
Use before kNN/visualization; not always before trees (trees handle high dim differently).

### t-SNE / UMAP
Nonlinear visualization of high-dim embeddings; not for general feature engineering blindly.

---

## D11. Anomaly / Outlier detection (light)
Isolation Forest, One-Class SVM, reconstruction error (autoencoders), residual analysis.  
Predictive maintenance sometimes framed as rare-event detection (your failure rate 3.39%).

---

## D12. Algorithm selection cheat sheet

| Situation | Start with |
|-----------|------------|
| Tabular binary, need baseline | Logistic Regression |
| Tabular, nonlinear, medium data | Random Forest / XGBoost |
| Huge sparse text (classic) | Linear models / Naive Bayes / linear SVM |
| Images | CNNs / ViTs (DL) |
| Sequences / language | Transformers / LLMs |
| Need probabilities + interpretability | LR / calibrated trees |
| Heavy imbalance | Boosting + class weights + right metrics |
| Clusters unknown | k-Means / DBSCAN + domain check |

---

# PART E — METRICS, VALIDATION, IMBALANCE (INTERVIEW CRITICAL)

## E1. Confusion Matrix

```
                 Predicted Pos     Predicted Neg
Actual Pos         TP                FN
Actual Neg         FP                TN
```

**Costs differ by domain:**
- Medical / equipment failure: FN often catastrophic
- Spam / ads: FP may be costly
- **Always ask:** cost(FP) vs cost(FN)?

---

## E2. Classification metrics — FORMULAS (MEMORIZE)

\[
\mathrm{Accuracy}=\frac{TP+TN}{TP+TN+FP+FN}
\]

\[
\mathrm{Precision}=\frac{TP}{TP+FP}
\]

\[
\mathrm{Recall\ (Sensitivity\ /\ TPR)}=\frac{TP}{TP+FN}
\]

\[
\mathrm{Specificity}=\frac{TN}{TN+FP}
\]

\[
\mathrm{F1}=\frac{2\cdot Precision\cdot Recall}{Precision+Recall}
\]

\[
\mathrm{FPR}=\frac{FP}{FP+TN}
\]

**F-beta:** weights recall higher if \(\beta>1\).

### When accuracy lies
Class imbalance (your 3.39% failures). Majority classifier looks great, catches zero failures.

---

## E3. ROC, PR curves, AUC

### ROC
X: FPR, Y: TPR across thresholds.  
**ROC-AUC:** probability a random positive ranks above a random negative.

### PR curve
Precision vs Recall — **better for heavy imbalance** than ROC sometimes, because ROC can look optimistic with many TNs.

**Interview nuance:**  
> “I reported ROC-AUC 0.9712 and F1 0.7338. With 3.4% positives, I also watch precision-recall carefully because ops hate false alarms.”

### Threshold selection
Default 0.5 rarely optimal. Choose threshold from business: e.g., maximize F1, or constrain precision ≥ X, or expected cost minimization.

---

## E4. Regression metrics

| Metric | Formula idea | Notes |
|--------|--------------|-------|
| MAE | mean \|y−ŷ\| | Robust-ish |
| MSE | mean (y−ŷ)² | Punishes large errors |
| RMSE | √MSE | Same units as y |
| R² | 1 − SS_res/SS_tot | Variance explained; can be misleading |

---

## E5. Ranking / retrieval metrics (RAG & search)

| Metric | Meaning |
|--------|---------|
| Precision@K | Of top-K retrieved, fraction relevant |
| Recall@K | Of all relevant, fraction in top-K |
| MRR | Mean reciprocal rank of first relevant |
| nDCG | Discounted cumulative gain, order-aware |
| Hit Rate@K | Whether any relevant in top-K |

**FinSight line:** Top-K=5 chunks; you’d evaluate whether cited pages actually support the answer (faithfulness) + retrieval hit rate.

---

## E6. Calibration
Predicted probability should match reality (of events predicted 0.7, ~70% should occur).  
Check reliability diagrams; calibrate with Platt scaling / isotonic if needed.  
Important for risk scores (your Health/Risk %).

---

## E7. Validation strategies

| Method | Use |
|--------|-----|
| Holdout train/val/test | Simple baseline |
| k-Fold CV | Better estimate, small data |
| Stratified k-Fold | Classification imbalance |
| Time-series split | Temporal data — never random shuffle future into past |
| Group split | Same user/machine not in train and test |

**Leakage killers:**
- Scaling before split
- Feature computed using future labels
- Duplicate near-identical rows across split
- Target encoding without CV discipline

---

## E8. Class imbalance playbook (FULL)

1. **Correct metric** (F1, PR-AUC, recall at fixed precision)
2. **Resampling:** undersample majority / oversample minority / SMOTE (careful: synthetic can mislead)
3. **Class weights** / `scale_pos_weight`
4. **Threshold tuning**
5. **Anomaly detection framing** if positives ultra-rare
6. **More real minority data** if possible (best)

**Your stack:** stratified split + class_weight/balanced + XGB scale_pos_weight≈10 + select by F1 then AUC.

---

## E9. Error analysis (senior move)

Slice metrics by subgroup (equipment type L/M/H, score bins).  
Inspect FP/FN cases.  
Confusion between failure modes.  
This beats blindly stacking models.

---

# PART F — DEEP LEARNING

## F1. Neural network basics

**Neuron:** \(a=\phi(Wx+b)\)  
**MLP:** stack layers of linear transforms + nonlinear activations.

### Activations
| Act | Notes |
|-----|-------|
| Sigmoid | Saturates; used in binary output |
| Tanh | Zero-centered; still saturates |
| ReLU | Default hidden; dying ReLU risk |
| GELU / SiLU | Transformers often |
| Softmax | Multi-class output |

### Loss functions
- Classification: cross-entropy
- Regression: MSE/MAE
- Embeddings: contrastive / InfoNCE (advanced)

### Backpropagation
Compute gradients via chain rule; autograd frameworks (PyTorch) do this.

### Optimizers
| Opt | Idea |
|-----|------|
| SGD | Basic |
| SGD+momentum | Velocity |
| Adam | Adaptive per-param LR — common default |
| AdamW | Adam + decoupled weight decay — Transformers |

### Regularization in DL
Dropout, weight decay, data aug, early stop, batch norm / layer norm.

### Batch Norm vs Layer Norm
- BN: normalize across batch (CNNs classic)
- LN: normalize across features (Transformers / NLP)

---

## F2. CNN intuition (vision)
Local filters, weight sharing, hierarchy: edges → textures → objects.  
Pooling downsamples. Transfer learning from ImageNet common.

## F3. RNN / LSTM / GRU (sequences — historical)
Maintain hidden state over time. LSTM gates fix vanishing gradients somewhat.  
Mostly replaced by Transformers for language, but know why RNNs struggled (sequential training, long-range).

## F4. Vanishing / exploding gradients
Deep/sigmoidal nets: gradients shrink/explode.  
Fixes: ReLU, residual connections, careful init, gradient clipping, normalization.

## F5. Residual connections (ResNet idea)
Learn \(F(x)+x\) — easier to optimize deep nets. Transformers use residuals everywhere.

## F6. Embedding layers
Map discrete IDs (words, users) → dense vectors — learned or pretrained.

## F7. Transfer learning / fine-tuning
Pretrain on big data → fine-tune on task. Foundation of modern NLP/vision.  
Parameter-efficient fine-tuning: LoRA / adapters (LLM interviews).

## F8. Overfitting DL specially
Huge capacity → memorize. Need more data, aug, dropout, early stop, smaller model.

---

# PART G — NLP, TRANSFORMERS, LLMs, RAG (AI INTERVIEW CORE)

## G1. Classical NLP pipeline (still asked)

1. Tokenization / normalization
2. Features: Bag-of-Words, TF-IDF
3. Models: Naive Bayes, Linear SVM, logistic
4. Metrics: accuracy/F1 for classification

### TF-IDF intuition
\[
\mathrm{TFIDF}(t,d)=\mathrm{tf}(t,d)\times\log\frac{N}{\mathrm{df}(t)}
\]
High if term frequent in doc but rare in corpus.

---

## G2. Word embeddings (Word2Vec / GloVe intuition)
Dense vectors: king−man+woman≈queen geometry.  
Predict context (skip-gram) or from context (CBOW). Static embeddings (one vector per word type).

---

## G3. Transformers — ARCHITECTURE YOU MUST EXPLAIN

### Self-Attention (heart)
For each token, compute Query, Key, Value:
\[
\mathrm{Attention}(Q,K,V)=\mathrm{softmax}\left(\frac{QK^\top}{\sqrt{d_k}}\right)V
\]

**Intuition:** each token builds a weighted mix of other tokens’ values based on query-key similarity.

**Why scale \(\sqrt{d_k}\)?** Keep dot products from getting huge → softmax saturating.

### Multi-Head Attention
Several attention heads in parallel — different subspaces (syntax vs long-range, etc.).

### Transformer block
```
x → LayerNorm → Multi-Head Attn → residual
  → LayerNorm → FeedForward MLP → residual
```
(Pre-LN vs Post-LN variants exist.)

### Positional encoding
Attention is permutation-invariant — need position signals (sinusoidal or learned; RoPE in modern LLMs).

### Encoder vs Decoder vs Encoder-Decoder
| Type | Example | Use |
|------|---------|-----|
| Encoder-only | BERT | Understanding, classification |
| Decoder-only | GPT | Generation / LLMs |
| Enc-Dec | T5, classic Transformer | Translation, seq2seq |

### Causal (autoregressive) mask
Decoder can only attend to past tokens when generating next token.

---

## G4. BERT vs GPT (classic comparison question)

| | BERT | GPT |
|--|------|-----|
| Architecture | Encoder | Decoder |
| Training | Masked LM (+NSP historically) | Next-token prediction |
| Bidirectional? | Yes (within mask setup) | Unidirectional (causal) |
| Best at | Embeddings, classification, NER | Open-ended generation, chat |

---

## G5. Large Language Models (LLMs)

### Pretraining objective
Next-token prediction on internet-scale text → world knowledge + language skill in weights.

### Scaling laws (intuition)
More params + more data + more compute → better loss, with trade-offs (Chinchilla: data matters, not only params).

### Alignment stack (high level)
1. Pretrain
2. Supervised Fine-Tuning (SFT) on instructions
3. Preference optimization / RLHF (reward model + PPO) or DPO
→ helpful, harmless, honest behaviors

### Inference concepts
- **Temperature:** higher → more random
- **Top-k / top-p (nucleus):** truncate sampling distribution
- **Max tokens / stop sequences**
- **Context window:** max tokens model can see
- **KV cache:** speed up autoregressive decoding

### Hallucination
Fluent falsehoods. Mitigate: RAG grounding, tool use, lower temp, citations, abstain prompts, eval.

### Prompt engineering patterns
- System role + constraints
- Few-shot examples
- Chain-of-thought (careful in prod)
- Structured output / JSON schema
- Tool calling / function calling

### Tokens & cost
Billing ≈ tokens in + tokens out. Chunking & retrieval reduce prompt bloat.

---

## G6. Embeddings for retrieval (FinSight gold)

**Embedding model:** text → \(\mathbb{R}^d\) (e.g., OpenAI `text-embedding-3-small`, d=1536)

**Properties wanted:** semantic similarity ≈ vector closeness (cosine)

**Cosine similarity:**
\[
\cos(a,b)=\frac{a\cdot b}{\|a\|\|b\|}
\]

**Why not chat model for search?** Chat generates language; embedding models are trained/optimized for semantic similarity geometry & cheaper at scale.

---

## G7. RAG — Retrieval-Augmented Generation (FULL)

### Definition
Retrieve external knowledge → put into prompt → generate answer conditioned on evidence.

### Why RAG vs fine-tuning?
| | RAG | Fine-tune |
|--|-----|-----------|
| New docs | Instant index update | Retrain/expensive |
| Citations | Natural | Harder |
| Hallucinations | Reduced if grounded | Still possible |
| Private data | Keep in your DB | Risk of memorization issues |

### Full pipeline (memorize)
```
Ingest → Parse → Chunk → Embed → Index (vector DB)
Query → Embed → Retrieve top-K (± filter/rerank) → Build prompt → LLM → Answer + citations
```

### Chunking
- Size trade-off: too small = fragmented meaning; too large = diluted retrieval + token cost
- Overlap preserves boundary context
- **Your FinSight:** 1000 / 200 overlap

### Vector DB
Stores vectors + metadata; ANN search (HNSW, IVF…). Pinecone managed serverless.

### Hybrid search
BM25 (keyword) + vector (semantic) — exact figures (“₹1,23,456”) often need keyword.

### Reranking
Retrieve 50 → cross-encoder rerank → top 5 to LLM. Improves precision.

### RAG failure modes
| Failure | Fix |
|---------|-----|
| Bad chunking | Structure-aware splits, tables |
| Wrong top-K | Hybrid + rerank, tune K |
| Context stuffing noise | Compression / rerank |
| Prompt ignores context | Stronger system prompt, citations required |
| Stale index | Re-ingest pipeline |
| Scanned PDFs | OCR |
| Prompt injection in docs | Filter/sanitize |

### RAG evaluation
- Retrieval: Recall@K, MRR
- Generation: faithfulness, answer relevance, context relevance (RAGAS-style ideas)
- Human eval for finance-critical answers

### Anti-hallucination checklist
Grounding + abstain + low temp + citations + eval harness.

---

## G8. Agents & tool use (modern interviews)

**Agent:** LLM that plans + calls tools (search, SQL, calculator, APIs) in a loop.  
**Risks:** infinite loops, unsafe tools, cost, non-determinism.  
**Production:** strict tool allowlists, timeouts, tracing, human approval for irreversible actions.

**Pramana angle:** multi-step workflow automation is a controlled agent-like pipeline (extract → validate → route), not free-form agent chaos.

---

## G9. Multimodal (light)
Vision-language models; OCR for docs; audio ASR. For FinSight improvement: Textract/OCR scanned reports.

---

## G10. LLM security (asked more now)
- Prompt injection
- Data exfiltration via tools
- PII leakage into prompts/logs
- Jailbreaks
Mitigations: input/output filters, least-privilege tools, don’t put secrets in prompts, red-team.

---

## G11. Comparing your two AI modes (killer interview contrast)

| | Tata (Classical ML) | FinSight (GenAI RAG) |
|--|---------------------|----------------------|
| Data | Structured sensors | Unstructured PDFs |
| Model | XGBoost | Embeddings + GPT |
| Output | Failure probability | Natural language + citations |
| Risk | False alarms / missed failures | Hallucination / wrong citation |
| Metric | F1, AUC | Faithfulness, retrieval hit, UX |

> “I can work both sides: classical ML for tabular decisions and LLM systems for knowledge workflows.”

---

# PART H — ML SYSTEM DESIGN & MLOPS

## H1. How to answer “Design an ML system for X”

Framework (speak in this order):
1. **Clarify goals & constraints** (latency, cost, accuracy, compliance)
2. **Define predictions & actions** (what decision happens?)
3. **Choose metric tied to business cost**
4. **Data:** sources, labels, volume, leakage risks, privacy
5. **Features / representation**
6. **Model candidates** (start simple)
7. **Training & validation design**
8. **Inference architecture** (batch vs online)
9. **Feedback loop / monitoring / drift**
10. **Failure modes & human override**

---

## H2. Batch vs real-time inference

| | Batch | Real-time |
|--|-------|-----------|
| Example | Nightly risk scores | Fraud check <100ms |
| Pattern | Schedule job → write table/JSON | Sync API / streaming |
| Your Tata dashboard | Mostly batch-style artifacts → API | Can evolve to online scoring |

---

## H3. Feature store intuition
Central place for consistent features for train & serve — prevents train-serve skew.

**Train-serve skew:** feature computed differently in training vs production → silent death.

---

## H4. Monitoring production ML

Watch:
- Input drift (feature distributions shift)
- Prediction drift
- Performance drift (needs delayed labels)
- Latency, error rates, throughput
- Data quality (null spikes)

**Concept drift:** P(y|x) changes over time.  
**Data drift:** P(x) changes.

Retrain triggers: scheduled + performance drop + drift alerts.

---

## H5. MLOps lifecycle
```
Data version → Code version → Experiment track → Registry → Deploy → Monitor → Retrain
```
Tools (names to know): MLflow, Weights & Biases, Feast, Kubeflow, Airflow, Docker/K8s, CI/CD for models.

---

## H6. Example designs (practice out loud)

### Design 1: Predictive maintenance (you already built)
Sensors → FE → XGB → P(fail) → threshold/risk tiers → work orders → feedback from actual failures.

### Design 2: Document Q&A (FinSight)
Ingest → chunk → embed → Pinecone → retrieve → LLM → cite → log thumbs up/down → eval set.

### Design 3: Recommendation (classic FAANG)
Candidate generation → ranking model → re-rank → diversity → offline AUC/nDCG + online A/B.

### Design 4: Fraud detection
Streaming features → model score → rules overlay → human review queue → precision at ops capacity.

---

## H7. Latency–cost–quality triangle (LLM systems)
- Bigger model → quality ↑ cost ↑ latency ↑
- More context → quality? ↑ cost ↑
- Higher top-K → more evidence, more noise/cost
- Cache frequent queries
- Use small model for easy queries, big for hard (routing)

---

# PART I — CODING PATTERNS FOR ML INTERVIEWS

## I1. Python fluency checklist
- List/dict comprehensions
- `numpy` vectorization vs loops
- `pandas` groupby, merge, missing values
- sklearn `Pipeline`, `ColumnTransformer`, `train_test_split`, metrics
- Read a confusion matrix from `sklearn.metrics`

## I2. Implement from scratch (practice)
Be able to code:
1. Train/test split
2. Accuracy / precision / recall / F1 from TP,FP,FN,TN
3. Gradient descent for linear regression (numpy)
4. Softmax + cross-entropy (numerically stable with max subtraction)
5. k-Means iteration
6. Cosine similarity between vectors
7. Simple TF-IDF or BoW counter
8. Stratified split logic
9. Threshold sweep to maximize F1
10. Chunk text with overlap

## I3. Complexity awareness
kNN inference O(n·d) naive; need ANN for scale (LSH, HNSW) — why Pinecone exists.

## I4. SQL for ML interviews
- JOINs for feature tables
- Window functions (lag features for time series)
- Aggregations for FE
- Avoid leakage: features only using past timestamps

## I5. DSA still matters for ML roles
Arrays, hashing, heaps (top-K), graphs light, two pointers.  
Amazon/FAANG ML roles often still have SDS coding rounds.

---

# PART J — 150+ INTERVIEW Q&A RAPID FIRE

### Foundations
**Q1. What is ML?**  
A: Algorithms improving at task T with experience E measured by P.

**Q2. Supervised vs unsupervised?**  
A: Labels vs no labels.

**Q3. Classification vs regression?**  
A: Discrete labels vs continuous targets.

**Q4. What is a hypothesis class?**  
A: Set of functions the algorithm can learn (e.g., linear classifiers).

**Q5. Parametric vs non-parametric?**  
A: Fixed params vs capacity growing with data.

**Q6. What is inductive bias?**  
A: Assumptions a model makes to generalize (linearity, smoothness, tree partitions…).

### Bias variance & generalization
**Q7. Bias-variance tradeoff?**  
A: Error split into wrong assumptions vs sensitivity to training set + noise.

**Q8. How detect overfitting?**  
A: Train good, val/test poor; gap grows with complexity.

**Q9. How fix overfitting?**  
A: More data, regularization, simpler model, dropout, early stop, aug.

**Q10. How fix underfitting?**  
A: Richer model/features, train longer, less regularization.

### Data & validation
**Q11. Why split data?**  
A: Estimate generalization; avoid optimistic training scores.

**Q12. What is leakage?**  
A: Info from outside legitimate training available at train time → fake metrics.

**Q13. Stratified split?**  
A: Preserve class proportions.

**Q14. Why not shuffle time series?**  
A: Future would leak into past training.

**Q15. Cross-validation?**  
A: Rotate val folds for stabler estimate.

### Metrics
**Q16. Accuracy fails when?**  
A: Imbalance / unequal error costs.

**Q17. Precision vs recall?**  
A: Purity of positive predictions vs coverage of actual positives.

**Q18. F1?**  
A: Harmonic mean of precision & recall.

**Q19. ROC-AUC?**  
A: Ranking quality across thresholds.

**Q20. PR-AUC preferred when?**  
A: Heavy imbalance often.

**Q21. What is a threshold?**  
A: Cut on score/probability to decide class; tune to business.

**Q22. Calibration?**  
A: Probabilities match empirical frequencies.

### Linear models
**Q23. OLS closed form?**  
A: \((X^\top X)^{-1}X^\top y\).

**Q24. Multicollinearity problem?**  
A: Unstable coefficients; regularize or drop/combine features.

**Q25. L1 vs L2?**  
A: L1 sparsifies; L2 shrinks smoothly.

**Q26. Logistic why sigmoid?**  
A: Map score to (0,1) probability; log-odds linear.

**Q27. Log-odds?**  
A: \(\log\frac{p}{1-p}=w^\top x\).

**Q28. Is LR a classifier or regressor?**  
A: Linear model for log-odds; used as probabilistic classifier.

### Trees & ensembles
**Q29. How trees split?**  
A: Maximize information gain / minimize Gini impurity.

**Q30. Why trees overfit?**  
A: Can memorize with deep enough partitions.

**Q31. Bagging vs boosting?**  
A: Parallel variance reduction vs sequential bias/residual reduction.

**Q32. Random Forest randomness sources?**  
A: Bootstrap samples + feature subsets at splits.

**Q33. Why XGBoost strong on tabular?**  
A: Boosted trees + regularization + handling imbalance + nonlinear interactions.

**Q34. scale_pos_weight?**  
A: Upweight minority grads roughly \(N_-/N_+\).

**Q35. Feature importance caveats?**  
A: Correlated features share/steal importance; not causal.

### SVM / kNN / NB
**Q36. Max margin intuition?**  
A: Fatter margin → better generalization often.

**Q37. Kernel trick?**  
A: Compute inner products in feature space without explicit map.

**Q38. Hinge vs log loss?**  
A: Margin-based vs probabilistic likelihood.

**Q39. kNN curse of dimensionality?**  
A: Distances concentrate; neighbors less meaningful.

**Q40. Naive Bayes “naive”?**  
A: Conditional independence assumption.

### Clustering / PCA
**Q41. How choose k in k-Means?**  
A: Elbow, silhouette, domain.

**Q42. k-Means assumptions?**  
A: Spherical-ish equal clusters; needs scaling.

**Q43. PCA goal?**  
A: Orthogonal directions of max variance.

**Q44. DBSCAN advantage?**  
A: Arbitrary shapes + noise labeling; no k.

### Optimization
**Q45. Gradient descent?**  
A: Walk opposite gradient of loss.

**Q46. Learning rate effects?**  
A: High diverge; low slow.

**Q47. Local minima worry?**  
A: Deep nets nonconvex; saddles common; still trains.

**Q48. Adam vs SGD?**  
A: Adam adaptive, faster start; SGD+schedule sometimes better final gen.

**Q49. Batch size tradeoff?**  
A: Large stable/fast hardware use; small noisier regularization effect.

### Deep learning
**Q50. Why nonlinear activations?**  
A: Else stack of linears = one linear.

**Q51. ReLU advantage?**  
A: Sparse grads, reduces saturation vs sigmoid.

**Q52. Dropout?**  
A: Randomly drop units → ensemble-ish regularization.

**Q53. BatchNorm purpose?**  
A: Stabilize distributions, help train deeper nets.

**Q54. Vanishing gradients?**  
A: Gradients shrink through many layers/sigmoids.

**Q55. Residual connection?**  
A: Add input to block output — ease deep optimization.

**Q56. Softmax?**  
A: Convert logits to categorical distribution.

**Q57. Cross-entropy with softmax?**  
A: Standard multi-class loss; numerically combine carefully.

**Q58. Embedding layer?**  
A: Learnable lookup table id→vector.

**Q59. CNN inductive bias?**  
A: Locality + translation equivariance via weight sharing.

**Q60. Transfer learning?**  
A: Reuse pretrained features/weights on new task.

### NLP / Transformers
**Q61. TF-IDF?**  
A: Importance = local freq × inverse corpus freq.

**Q62. Self-attention?**  
A: Weighted combination of values by query-key scores.

**Q63. Why multi-head?**  
A: Multiple relation patterns in parallel.

**Q64. Why divide by sqrt(d_k)?**  
A: Control variance of dots for stable softmax.

**Q65. Positional encoding needed because?**  
A: Attention has no inherent order.

**Q66. BERT vs GPT?**  
A: Encoder MLM bidirectional vs decoder causal LM.

**Q67. Context window?**  
A: Max tokens model can attend over.

**Q68. Temperature?**  
A: Softmax sharpness for sampling.

**Q69. Top-p sampling?**  
A: Sample from smallest set with cumulative prob ≥ p.

**Q70. What is a token?**  
A: Subword piece from tokenizer.

**Q71. Hallucination?**  
A: Confident false content.

**Q72. RLHF purpose?**  
A: Align model with human preferences beyond next-token.

**Q73. LoRA?**  
A: Low-rank adapters — efficient fine-tune.

**Q74. Prompt injection?**  
A: Malicious text hijacks model instructions.

**Q75. Perplexity?**  
A: Exp of cross-entropy — LM uncertainty metric.

### Embeddings & RAG
**Q76. What is an embedding?**  
A: Dense vector representing meaning.

**Q77. Cosine vs Euclidean?**  
A: Cosine = angle/direction; common for text embeddings.

**Q78. What is RAG?**  
A: Retrieve then generate with context.

**Q79. Why chunk?**  
A: Fit context, improve retrieval granularity.

**Q80. Why overlap chunks?**  
A: Preserve sentences split across boundaries.

**Q81. Vector DB role?**  
A: ANN similarity search at scale + metadata filters.

**Q82. Hybrid search?**  
A: Keyword + semantic.

**Q83. Reranker?**  
A: Heavier model reorders retrieved candidates.

**Q84. How evaluate RAG?**  
A: Retrieval Recall@K + answer faithfulness/relevance + human review.

**Q85. RAG vs fine-tune for company PDFs?**  
A: RAG — updateable, citable, cheaper for changing corpora.

**Q86. Metadata filtering?**  
A: Restrict search (e.g., one document_id) like FinSight.

**Q87. Top-K tradeoff?**  
A: Higher recall potential vs noise/cost.

**Q88. Embedding dim mismatch?**  
A: Index dimension must match model output (1536).

### Imbalance & maintenance case
**Q89. Why F1 over accuracy on 3% failures?**  
A: Accuracy dominated by majority class.

**Q90. What does high recall low precision mean?**  
A: Catch many failures but many false alarms (LR in your table).

**Q91. Business cost framing?**  
A: Cost of downtime vs cost of unnecessary maintenance.

**Q92. Health score formula?**  
A: (1−P(fail))×100.

**Q93. Why not use failure-mode columns as features?**  
A: Leakage — they are diagnostic labels tied to the event.

### MLOps / systems
**Q94. Train-serve skew?**  
A: Feature mismatch between train and prod.

**Q95. Data drift vs concept drift?**  
A: P(x) shift vs P(y|x) shift.

**Q96. Online vs batch prediction?**  
A: Latency path differs; architecture differs.

**Q97. Shadow mode deploy?**  
A: Model scores in prod without acting — compare safely.

**Q98. Canary deploy?**  
A: Route small traffic % to new model.

**Q99. Why monitor latency for LLMs?**  
A: UX + cost; cold starts; long contexts.

**Q100. Feature store?**  
A: Consistent feature compute/serve.

### Probability / math short
**Q101. Bayes theorem?**  
A: P(H|E)=P(E|H)P(H)/P(E).

**Q102. Independence?**  
A: Joint = product of margins.

**Q103. Expectation linearity?**  
A: E[aX+bY]=aE[X]+bE[Y] always.

**Q104. Var(aX)?**  
A: a²Var(X).

**Q105. MLE idea?**  
A: Params maximizing data likelihood.

**Q106. Softmax derivative intuition?**  
A: Coupled probabilities; used with CE.

**Q107. Dot product as similarity?**  
A: Larger when vectors align & have magnitude; cosine normalizes magnitude.

**Q108. Convex loss advantage?**  
A: Unique global min for many linear models.

### Product / judgment
**Q109. First model in a new problem?**  
A: Simple baseline (LR/RF) + strong metric + error analysis.

**Q110. When deep learning over XGBoost for tabular?**  
A: Usually XGB/LGBM still strong; DL when huge data/multimodal/complex.

**Q111. When classical ML over LLM?**  
A: Structured predictions, tight latency/cost, calibrated scores, tabular sensors.

**Q112. When LLM over classical?**  
A: Language understanding/generation, unstructured docs, tools/workflows.

**Q113. How to set success for FinSight?**  
A: Citation-supported correct answers %, user time saved, abstain when unknown.

**Q114. How to set success for maintenance?**  
A: Precision/recall at ops capacity, downtime avoided, false alarm rate.

**Q115. Ethical issue example?**  
A: Biased data → unfair outcomes; privacy of documents/user data.

### Extra rapid (116–150)
**Q116. One-hot vs embeddings for categories?**  
A: One-hot simple/sparse; embeddings for high cardinality + DL.

**Q117. Target encoding risk?**  
A: Leakage if not CV-safe.

**Q118. Outliers treatment?**  
A: Depends — winsorize, robust models (trees), investigate sensor faults.

**Q119. Missing values?**  
A: Drop/impute/indicator; trees may handle natively (XGB).

**Q120. StandardScaler why?**  
A: Equalize scales for distance/linear/gradient methods.

**Q121. Tree needs scaling?**  
A: Usually no.

**Q122. Ensemble definition?**  
A: Combine multiple models for better generalization.

**Q123. Stacking?**  
A: Meta-model on base model outputs.

**Q124. Early stopping?**  
A: Halt when val metric stops improving.

**Q125. Learning curve?**  
A: Metric vs dataset size / training steps.

**Q126. Precision@K for recommender?**  
A: Fraction of top-K recommended that are relevant.

**Q127. Cold start problem?**  
A: New user/item lacks history.

**Q128. Exploration vs exploitation?**  
A: Bandits/RL — learn vs earn.

**Q129. Autoregressive LM?**  
A: Predict next token given past.

**Q130. Masked LM?**  
A: Predict masked tokens from bidirectional context.

**Q131. Sequence length limit issues?**  
A: Memory O(n²) attention classic; long-context variants exist.

**Q132. Quantization?**  
A: Lower bit weights for faster/cheaper inference.

**Q133. Distillation?**  
A: Small student mimics big teacher.

**Q134. Evaluation set hygiene?**  
A: No contamination; representative; frozen golden set for RAG.

**Q135. Human eval importance?**  
A: Automatic metrics miss usefulness/safety.

**Q136. Confidence vs correctness?**  
A: Models can be confident and wrong — especially LLMs.

**Q137. Guardrails?**  
A: Filters, policies, tool restrictions, grounded answers.

**Q138. Structured output?**  
A: JSON schema / constrained decoding for pipelines (Pramana).

**Q139. Idempotent ingestion?**  
A: Re-uploading same doc shouldn’t corrupt index blindly.

**Q140. Chunk vs document embeddings?**  
A: Chunks for precise retrieval; doc-level for routing.

**Q141. MMR diversity?**  
A: Diversify retrieved passages to reduce redundancy.

**Q142. Agent loop?**  
A: Plan → act tool → observe → repeat until stop.

**Q143. Determinism in ML?**  
A: Seeds help but not always full; LLMs sampling nondeterministic.

**Q144. Reproducibility stack?**  
A: Seed, data version, code version, env lock.

**Q145. Blue/green for models?**  
A: Two environments; switch traffic after validation.

**Q146. SLA for ML API?**  
A: Latency/availability objectives — design caching/timeouts.

**Q147. Cost spike in LLM app?**  
A: Long contexts, retries, abuse — need rate limits + smaller models.

**Q148. PII in embeddings?**  
A: Can leak sensitive info — scrub / access control / private indices.

**Q149. Why citations in finance RAG?**  
A: Auditability; trust; reduce silent hallucination risk.

**Q150. Your strongest ML story in 20s?**  
A: “Imbalanced predictive maintenance: compared LR→XGB, optimized F1/AUC not accuracy, shipped risk scores to a dashboard.”

**Q151. Your strongest AI story in 20s?**  
A: “FinSight RAG: chunk/embed/Pinecone/retrieve/GPT with page citations and production deploy.”

**Q152. Difference AI vs ML?**  
A: AI = broad field of intelligent behavior; ML = learn from data subset of AI; DL = neural ML; GenAI = generate content.

**Q153. What is deep learning?**  
A: ML with multi-layer neural nets learning hierarchical representations.

**Q154. What is generative AI?**  
A: Models that generate text/images/etc. from learned distributions (LLMs, diffusion).

**Q155. Foundation model?**  
A: Large pretrained model adaptable to many downstream tasks.

---

# PART K — CHEAT SHEETS

## K1. Formula wall

```
sigmoid(z) = 1/(1+e^{-z})
softmax(z_i) = e^{z_i}/Σ e^{z_j}
BCE = -[y log p + (1-y)log(1-p)]
MSE = mean((y-ŷ)^2)
Precision = TP/(TP+FP)
Recall = TP/(TP+FN)
F1 = 2PR/(P+R)
Accuracy = (TP+TN)/N
cos(a,b) = (a·b)/(||a|| ||b||)
GD: θ ← θ - η ∇L
Attention = softmax(QK^T/√d_k) V
TFIDF = tf * log(N/df)
Health = (1-P)*100
scale_pos_weight ≈ N_neg/N_pos
CO2e ≈ Carbon * 3.67   (if ESG/carbon side Q)
```

## K2. Model choice in 10 seconds

```
Tabular + strong accuracy need → XGBoost/LightGBM
Need baseline / interpretability → Logistic Regression
Images → CNN / ViT
Text classify classic → TF-IDF + Linear
Text generate / Q&A docs → RAG + LLM
Clusters → k-Means/DBSCAN
Compress features → PCA
```

## K3. Debugging model performance

```
Train high, val low → overfit → regularize / more data
Both low → underfit / bad features / too strong reg / label noise
Val good, prod bad → drift / skew / leakage / different population
Great accuracy, useless ops → wrong metric / threshold
```

## K4. LLM app debugging

```
Wrong answers → retrieval miss? bad chunk? weak prompt? hallucination?
Slow → cold start, large K, long context, model size
Expensive → tokens, retries, no cache
Unsafe → injection, PII, missing filters
```

## K5. Numbers from YOUR work (bind concepts to memory)

```
Failures 339/10000 = 3.39%
XGB: Acc 0.9815 | P 0.7183 | R 0.7500 | F1 0.7338 | AUC 0.9712
FinSight: chunk 1000, overlap 200, top_k 5, dim 1536
Models: text-embedding-3-small + gpt-4o-mini
```

---

# PART L — 14-DAY MAGMA-LEVEL STUDY PLAN

| Day | Focus | Output check |
|-----|-------|--------------|
| 1 | Part B math + probability | Explain Bayes, gradient, cosine without notes |
| 2 | Part C foundations | Bias-variance + pipeline talk 5 min |
| 3 | LR + metrics + imbalance | Derive sigmoid + F1; imbalance playbook |
| 4 | Trees + RF + XGB | Compare bagging vs boosting; recite your table |
| 5 | SVM, kNN, NB, clustering, PCA | 30 flash Qs |
| 6 | Validation leakage + error analysis | Design split for time-series case |
| 7 | Deep learning Part F | Backprop intuition + Adam + residual |
| 8 | Transformers | Draw attention; BERT vs GPT |
| 9 | LLMs + prompting + risks | Hallucination & safety answers |
| 10 | RAG full + FinSight rehearsal | Whiteboard RAG + cite metrics |
| 11 | ML system design | 2 designs timed 20 min each |
| 12 | Coding from scratch | Implement F1, cosine, GD, chunker |
| 13 | 150 Q&A rapid fire | Score yourself; redo misses |
| 14 | Full mock | Intro + Tata + FinSight + 10 random ML Qs |

**Daily habit:** 5 formulas from memory + 1 project story + 10 rapid Qs.

---

# FINAL PAGE — “IF THEY ASK ANYTHING”

1. Start with a crisp definition.  
2. Give intuition with a tiny example.  
3. Mention trade-offs.  
4. Tie to Tata (tabular/imbalance/XGB) or FinSight (RAG/embeddings) or Pramana (LLM workflow).  
5. End with how you’d measure success in production.

**You are ready when:**
- You can derive Precision/Recall/F1 on a whiteboard
- You can explain attention in 60 seconds
- You can design RAG for a new document corpus in 5 minutes
- You can defend why accuracy is a trap on 3.39% failures
- You can contrast classical ML vs LLM systems like an engineer, not a hype deck

*— End of ML & AI Interview Bible —*  
*Study until you can teach it. That’s the Magma bar.*
