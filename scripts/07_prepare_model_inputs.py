#!/usr/bin/env python3
"""Prepare one modelling CSV per response from the long-form GPC dataset.

By default, only independently verified rows are accepted. Use
--allow-transcribed for exploratory work on the thesis-transcribed candidate
dataset; outputs retain verification_status and must not be reported as final.
"""
from pathlib import Path
import argparse
import pandas as pd

EXPECTED = {"fc":40,"fst":40,"fflex":25,"rcpt":55,"wa":55,"dm":25,"dFc":25}
FEATURES = ["GGBS_replacement_pct","Steel_fibre_volume_pct","Curing_age_days"]
RESPONSE_NAMES = {
 "fc":"Compressive_strength_MPa","fst":"Split_tensile_strength_MPa",
 "fflex":"Flexural_strength_MPa","rcpt":"RCPT_charge_C",
 "wa":"Water_absorption_pct","dm":"Acid_attack_weight_loss_pct",
 "dFc":"Acid_attack_compressive_strength_loss_pct"
}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--input",default="data/gpc_model_observations.csv.gz")
    p.add_argument("--output-dir",default="data/model_inputs")
    p.add_argument("--allow-transcribed",action="store_true")
    a=p.parse_args()
    df=pd.read_csv(a.input,compression="infer")
    required=["record_id","Mix_ID","FA_replacement_pct","GGBS_replacement_pct",
              "Steel_fibre_volume_pct","Curing_age_days","response_code","value",
              "unit","source_table","verification_status"]
    missing=[c for c in required if c not in df]
    if missing: raise ValueError(f"Missing columns: {missing}")
    if len(df)!=265: raise ValueError(f"Expected 265 GPC response records; found {len(df)}")
    if not a.allow_transcribed:
        bad=~df.verification_status.fillna("").astype(str).str.lower().eq("verified")
        if bad.any(): raise ValueError(f"{int(bad.sum())} records are not independently verified.")
    out=Path(a.output_dir); out.mkdir(parents=True,exist_ok=True)
    inventory=[]
    for code,n in EXPECTED.items():
        part=df[df.response_code.eq(code)].copy()
        if len(part)!=n: raise ValueError(f"{code}: expected {n} records; found {len(part)}")
        target=RESPONSE_NAMES[code]
        part=part.rename(columns={"value":target})
        part["Composition_Group"]=part["Mix_ID"]
        part=part[FEATURES+["Composition_Group",target,"record_id","unit",
                            "source_table","verification_status","verification_note"]]
        path=out/f"{target}.csv"
        part.to_csv(path,index=False)
        inventory.append({"response_code":code,"target":target,"rows":len(part),
                          "output":str(path),"exploratory_override":a.allow_transcribed})
    pd.DataFrame(inventory).to_csv(out/"model_input_inventory.csv",index=False)
    print(pd.DataFrame(inventory).to_string(index=False))

if __name__=="__main__":
    main()
