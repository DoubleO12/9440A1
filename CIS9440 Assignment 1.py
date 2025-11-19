#!/usr/bin/env python
# coding: utf-8

# In[22]:


import requests
import pandas as pd

url = "https://data.texas.gov/resource/vfba-b57j.json"
df = pd.read_json(url)

df

