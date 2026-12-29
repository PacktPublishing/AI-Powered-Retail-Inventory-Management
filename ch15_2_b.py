import glob
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def chunk_doc(path, chunk_size=400):
    text = open(path).read()
    paras = [p.strip() for p in text.split("\n\n") if p.strip()]
    chunks, cur = [], ""
    for p in paras:
        if len(cur) + len(p) < chunk_size:
            cur += "\n\n" + p
        else:
            if cur: chunks.append(cur.strip())
            cur = p
    if cur: chunks.append(cur.strip())
    return chunks

all_chunks, sources = [], []
for f in glob.glob("data/policies_and_sops/*.md"):
    for c in chunk_doc(f):
        all_chunks.append(c)
        sources.append(f.split("/")[-1])

print(f"Indexed {len(all_chunks)} chunks from {len(glob.glob('data/policies_and_sops/*.md'))} documents")

vectorizer = TfidfVectorizer(stop_words="english")
X = vectorizer.fit_transform(all_chunks)

query = "What is the reorder point formula and how is safety stock calculated for A-class SKUs?"
qv = vectorizer.transform([query])
sims = cosine_similarity(qv, X)[0]
top_idx = sims.argsort()[::-1][:3]
for i in top_idx:
    print(f"--- {sources[i]} (score {sims[i]:.3f}) ---")
    print(all_chunks[i][:200])
