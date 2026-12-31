"""Runs vi-scam on its public benchmark and saves a 2D map of the last layer.

    cd tools && uv run --with torch,transformers,scikit-learn,huggingface_hub python embed.py
"""
import json,torch,numpy as np
from transformers import AutoTokenizer,AutoModelForSequenceClassification as M
from huggingface_hub import hf_hub_download as d
rows=[json.loads(l) for l in open(d("Tiendat88/vi-scam-bench","test.jsonl",repo_type="dataset"))]
n="Tiendat88/vi-scam-mmbert-small"
t=AutoTokenizer.from_pretrained(n);m=M.from_pretrained(n).eval();torch.set_num_threads(4)
E=[];P=[]
with torch.no_grad():
  for i in range(0,len(rows),16):
    x=t([r["text"] for r in rows[i:i+16]],return_tensors="pt",padding=True,truncation=True,max_length=512)
    o=m(**x,output_hidden_states=True);h=o.hidden_states[-1];k=x["attention_mask"][...,None]
    E.append(((h*k).sum(1)/k.sum(1)).float().numpy());P.append(o.logits.sigmoid().float().numpy())
E=np.concatenate(E);P=np.concatenate(P)
from sklearn.manifold import TSNE
from sklearn.decomposition import PCA
Z=E/np.linalg.norm(E,axis=1,keepdims=True)
xy=TSNE(2,perplexity=22,init="pca",random_state=0,metric="cosine").fit_transform(Z)
pc=PCA(2).fit(Z);print("pca var",pc.explained_variance_ratio_)
L=[m.config.id2label[i] for i in range(P.shape[1])];print(L)
s=P[:,L.index("SCAM")]
y=np.array(["SCAM" in r["labels"] for r in rows]);print("tp",((s>=.35)&y).sum(),"fp",((s>=.35)&~y).sum(),"fn",((s<.35)&y).sum())
json.dump(dict(labels=L,rows=[dict(text=r["text"],labels=r["labels"],kind=r["kind"],xy=xy[i].tolist(),p=P[i].round(4).tolist()) for i,r in enumerate(rows)]),open("points.json","w"),ensure_ascii=False)
