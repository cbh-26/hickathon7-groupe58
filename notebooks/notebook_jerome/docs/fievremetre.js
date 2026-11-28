/* Fièvre-mètre: sklearn TfidfVectorizer(ngram_range=(1,2), sublinear_tf=True) + Ridge, in the browser.
   HI!CKATHON 2026 – Hi! PARIS – LGPL v3 */
function tokenize(text) {
  // same as sklearn's default token_pattern (?u)\b\w\w+\b after lowercasing
  return text.toLowerCase().match(/[\p{L}\p{N}\p{M}_]{2,}/gu) || [];
}
function buildIndex(model) {
  const idx = new Map();
  model.vocab.forEach((t, i) => idx.set(t, i));
  return idx;
}
function scoreText(text, model, index) {
  const toks = tokenize(text);
  const grams = toks.slice();
  for (let i = 0; i + 1 < toks.length; i++) grams.push(toks[i] + " " + toks[i + 1]);
  const counts = new Map();
  for (const g of grams) { const j = index.get(g); if (j !== undefined) counts.set(j, (counts.get(j) || 0) + 1); }
  const w = new Map(); let norm = 0;
  for (const [j, c] of counts) { const v = (1 + Math.log(c)) * model.idf[j]; w.set(j, v); norm += v * v; }
  norm = Math.sqrt(norm) || 1;
  const res = {};
  for (const [name, t] of Object.entries(model.targets)) {
    let s = t.intercept; const contrib = new Map();
    for (const [j, v] of w) { const c = (v / norm) * t.coef[j]; s += c; contrib.set(model.vocab[j], c); }
    let pct = 0; while (pct < 100 && t.quantiles[pct + 1] <= s) pct++;
    res[name] = { score: s, percentile: pct, contrib };
  }
  return { res, tokens: toks, known: counts.size };
}
if (typeof module !== "undefined") module.exports = { tokenize, buildIndex, scoreText };
