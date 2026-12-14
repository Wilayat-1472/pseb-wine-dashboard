from pathlib import Path
import streamlit as st, pandas as pd, numpy as np
from data_tools import clean_wine
st.set_page_config(page_title='Wine Chemistry Dashboard',layout='wide')
st.title('Wine Chemistry Dashboard')
x,audit=clean_wine(Path(__file__).with_name('wine.csv'))
labels=sorted(x.cultivar.unique()); nums=list(x.select_dtypes('number'))
picked=st.sidebar.multiselect('Cultivars',labels,default=labels)
metric=st.sidebar.selectbox('Feature',nums)
limits=st.sidebar.slider('Alcohol range',float(x.alcohol.min()),float(x.alcohol.max()),(float(x.alcohol.min()),float(x.alcohol.max())))
v=x[x.cultivar.isin(picked)&x.alcohol.between(*limits)]
if v.empty: st.info('No samples match the filters.');st.stop()
a,b,c=st.columns(3);a.metric('Samples',len(v));b.metric('Cultivars',v.cultivar.nunique());c.metric(f'Median {metric}',f'{v[metric].median():.2f}')
st.subheader('Cultivar counts');st.bar_chart(v.cultivar.value_counts())
st.subheader(f'{metric} histogram'); hist,edges=np.histogram(v[metric],bins=12);st.bar_chart(pd.Series(hist,index=edges[:-1],name='Count'))
st.subheader('Alcohol vs color intensity');st.scatter_chart(v,x='alcohol',y='color_intensity',color='cultivar')
st.caption(f"Full dataset calculated {audit['IQR_capped']} IQR-capped numeric cells. Filtered rows below.")
st.dataframe(v,hide_index=True)
