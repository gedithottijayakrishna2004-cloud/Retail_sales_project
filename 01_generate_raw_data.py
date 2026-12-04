"""Creates data/retail_raw.csv - a realistic, deliberately messy retail dataset (synthetic, for practice)."""
import numpy as np, pandas as pd
rng = np.random.default_rng(42)
N = 9000

cats = {
 "Furniture": {"Chairs":(150,600,.12),"Tables":(200,900,.02),"Bookcases":(100,500,.08),"Furnishings":(15,120,.30)},
 "Office Supplies": {"Paper":(5,60,.42),"Binders":(5,80,.35),"Storage":(20,250,.15),"Art":(5,50,.28),"Labels":(3,25,.40)},
 "Technology": {"Phones":(100,1200,.18),"Accessories":(10,200,.25),"Machines":(300,3000,.05),"Copiers":(500,4000,.30)},
}
geo = {
 "North": {"Delhi":["New Delhi"],"Punjab":["Ludhiana","Amritsar"],"Uttar Pradesh":["Lucknow","Noida"]},
 "South": {"Karnataka":["Bengaluru","Mysuru"],"Tamil Nadu":["Chennai","Coimbatore"],"Telangana":["Hyderabad"]},
 "East":  {"West Bengal":["Kolkata"],"Odisha":["Bhubaneswar"]},
 "West":  {"Maharashtra":["Mumbai","Pune"],"Gujarat":["Ahmedabad","Surat"]},
}
first = ["Aarav","Priya","Rohit","Sneha","Karthik","Anjali","Vikram","Meera","Arjun","Divya","Suresh","Lakshmi","Rahul","Pooja","Manoj","Kavya"]
last = ["Sharma","Reddy","Patel","Iyer","Singh","Nair","Das","Gupta","Rao","Mehta","Naidu","Kumar"]

# customers
cust = pd.DataFrame({
 "Customer ID":[f"CU-{i:04d}" for i in range(1,801)],
 "Customer Name":[f"{rng.choice(first)} {rng.choice(last)}" for _ in range(800)],
 "Segment":rng.choice(["Consumer","Corporate","Home Office"],800,p=[.52,.30,.18]),
})

rows=[]
months_w = np.array([.07,.06,.07,.07,.07,.07,.07,.08,.09,.10,.13,.12]); months_w/=months_w.sum()
for i in range(N):
    y = rng.choice([2022,2023,2024,2025],p=[.19,.23,.27,.31])
    m = rng.choice(range(1,13),p=months_w)
    d = rng.integers(1,29)
    od = pd.Timestamp(y,m,d)
    sd = od + pd.Timedelta(days=int(rng.integers(1,8)))
    c = cust.iloc[rng.integers(0,800)]
    region = rng.choice(list(geo),p=[.22,.30,.18,.30])
    state = rng.choice(list(geo[region])); city = rng.choice(geo[region][state])
    cat = rng.choice(list(cats),p=[.22,.58,.20]); sub = rng.choice(list(cats[cat]))
    lo,hi,margin = cats[cat][sub]
    price = round(rng.uniform(lo,hi)*80,2)             # INR
    qty = int(rng.choice([1,2,3,4,5,6],p=[.3,.28,.2,.12,.07,.03]))
    disc = float(rng.choice([0,.1,.2,.3,.4,.5],p=[.38,.17,.20,.13,.08,.04]))
    sales = round(price*qty*(1-disc),2)
    profit = round(sales*(margin-0.55*disc+rng.normal(0,.03)) ,2)
    rows.append([f"IN-{y}-{100000+i}",od,sd,rng.choice(["Standard","Second Class","First Class","Same Day"],p=[.6,.2,.15,.05]),
                 c["Customer ID"],c["Customer Name"],c["Segment"],region,state,city,cat,sub,
                 f"{sub} Item {rng.integers(1,30):02d}",sales,qty,disc,profit])
df = pd.DataFrame(rows,columns=["Order ID","Order Date","Ship Date","Ship Mode","Customer ID","Customer Name","Segment",
    "Region","State","City","Category","Sub-Category","Product Name","Sales","Quantity","Discount","Profit"])
df = df.sort_values("Order Date").reset_index(drop=True)

# ---- make it dirty ----
for col in ["Order Date","Ship Date"]:
    s = df[col].dt.strftime("%Y-%m-%d")
    idx = rng.choice(df.index,int(.15*N),replace=False)
    s.loc[idx] = df.loc[idx,col].dt.strftime("%d/%m/%Y")
    df[col]=s
df.loc[rng.choice(df.index,150,replace=False),"Region"]=np.nan
df.loc[rng.choice(df.index,60,replace=False),"Sales"]=np.nan
idx=rng.choice(df.index,200,replace=False); df.loc[idx,"Customer Name"]=" "+df.loc[idx,"Customer Name"]+"  "
idx=rng.choice(df.index,300,replace=False); df.loc[idx,"Segment"]=df.loc[idx,"Segment"].str.lower()
df = pd.concat([df,df.sample(120,random_state=1)]).sample(frac=1,random_state=2).reset_index(drop=True)
df.to_csv("data/retail_raw.csv",index=False)
print("Raw rows:",len(df))
