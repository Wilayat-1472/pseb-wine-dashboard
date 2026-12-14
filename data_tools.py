from pathlib import Path
import pandas as pd
def clean_wine(path):
    raw=pd.read_csv(path)
    x=raw.drop_duplicates().copy()
    numeric=x.select_dtypes('number').columns.tolist()
    missing=int(raw.isna().sum().sum())
    invalid=int((x[numeric]<0).sum().sum())
    x[numeric]=x[numeric].where(x[numeric]>=0)
    x=x[x.cultivar.isin(['class_0','class_1','class_2'])].copy()
    x[numeric]=x[numeric].fillna(x[numeric].median())
    q1,q3=x[numeric].quantile(.25),x[numeric].quantile(.75)
    spread=q3-q1
    lo,hi=q1-1.5*spread,q3+1.5*spread
    flags=x[numeric].lt(lo)|x[numeric].gt(hi)
    x[numeric]=x[numeric].clip(lo,hi,axis=1)
    assert x.notna().all().all() and x.cultivar.nunique()==3
    return x, {'rows_raw':len(raw),'rows_clean':len(x),'duplicates':int(raw.duplicated().sum()),'missing_raw':missing,'invalid_numeric':invalid,'IQR_capped':int(flags.sum().sum())}
