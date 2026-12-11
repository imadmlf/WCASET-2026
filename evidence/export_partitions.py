"""Partition generated CSVs for convenient inspection in GitHub."""
from pathlib import Path
import re
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]
def partition(source,folder,keys):
    d=pd.read_csv(source,float_precision="round_trip")
    folder.mkdir(exist_ok=True,parents=True)
    for key,g in d.groupby(keys,sort=False):
        if not isinstance(key,tuple): key=(key,)
        stem="__".join(re.sub(r"[^a-zA-Z0-9_-]+","_",str(k)).lower() for k in key)
        g.to_csv(folder/(stem+".csv"),index=False)
    return len(d)
if __name__=="__main__":
    assert partition(ROOT/"data/synthetic_evaluation_profiles.csv", ROOT/"data/profiles", ["benchmark","seed"])==11232
    assert partition(ROOT/"evidence/paired_authority_states.csv", ROOT/"evidence/paired_states", ["scenario","seed"])==2867
