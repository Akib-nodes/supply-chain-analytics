import csv, json, os
from collections import defaultdict

csv_path = r"E:\CSV FILES\SupplyChainDataset\unified_supply_chain_fixed.csv"
rows = []
with open(csv_path, 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        rows.append(row)

print(f"Loaded {len(rows)} rows")
print(f"Columns: {list(rows[0].keys())}")

def clean_num(val):
    if not val: return 0.0
    s = str(val).replace('BDT','').replace(' ','').replace(',','').strip()
    try: return float(s)
    except: return 0.0

loc_del = defaultdict(int)
loc_fail = defaultdict(int)
loc_ship = defaultdict(float)
loc_rev = defaultdict(float)
loc_qty = defaultdict(int)
supp_del = defaultdict(int)
supp_fail = defaultdict(int)
supp_rev = defaultdict(float)
supp_qty = defaultdict(int)
cat_del = defaultdict(int)
cat_rev = defaultdict(float)
cat_ship = defaultdict(float)
month_del = defaultdict(int)
month_fail = defaultdict(int)
loc_lead = defaultdict(list)
status_dist = defaultdict(int)

for row in rows:
    loc = row.get('warehouse_location','').strip()
    status = row.get('status','').strip()
    supp = row.get('supplier_name','').strip()
    cat = row.get('category','').strip()
    qty = clean_num(row.get('quantity',0))
    price = clean_num(row.get('unit_price',0))
    ship = clean_num(row.get('shipping_cost',0))
    try: lead = float(row.get('lead_time_days',0) or 0)
    except: lead = 0
    rev = qty * price
    
    status_dist[status] += 1
    
    if loc:
        if status == 'Delivered': loc_del[loc] += 1
        elif status in ('Cancelled','Returned'): loc_fail[loc] += 1
        loc_ship[loc] += ship
        loc_rev[loc] += rev
        loc_qty[loc] += qty
    
    if supp:
        if status == 'Delivered': supp_del[supp] += 1
        elif status in ('Cancelled','Returned'): supp_fail[supp] += 1
        supp_rev[supp] += rev
        supp_qty[supp] += qty
    
    if cat:
        if status == 'Delivered': cat_del[cat] += 1
        cat_rev[cat] += rev
        cat_ship[cat] += ship
    
    ds = row.get('order_date','').strip()
    if ds:
        parts = ds.replace('-','/').split('/')
        if len(parts) >= 3:
            mk = f"{parts[2]}/{parts[0].zfill(2)}"
            if status == 'Delivered': month_del[mk] += 1
            elif status in ('Cancelled','Returned'): month_fail[mk] += 1
    
    if lead > 0 and loc: loc_lead[loc].append(lead)

top10_del = sorted(loc_del.items(), key=lambda x: x[1], reverse=True)[:10]
top10_fail = sorted(loc_fail.items(), key=lambda x: x[1], reverse=True)[:10]
top10_ship = sorted(loc_ship.items(), key=lambda x: x[1], reverse=True)[:10]
top10_rev = sorted(loc_rev.items(), key=lambda x: x[1], reverse=True)[:10]
top10_supp = sorted(supp_rev.items(), key=lambda x: x[1], reverse=True)[:10]
cats = sorted(cat_rev.keys())
cat_data = [{'name': c, 'deliveries': cat_del.get(c,0), 'revenue': round(cat_rev.get(c,0),2), 'shipping': round(cat_ship.get(c,0),2)} for c in cats]
cat_data.sort(key=lambda x: x['revenue'], reverse=True)
months = sorted(set(list(month_del.keys()) + list(month_fail.keys())))
month_data = [{'month': m, 'delivered': month_del.get(m,0), 'failed': month_fail.get(m,0)} for m in months]
avg_lead = {k: round(sum(v)/len(v),1) for k,v in loc_lead.items()}
top10_lead = sorted(avg_lead.items(), key=lambda x: x[1])[:10]

data = {
    "top10_locations_deliveries": [{"location": l, "count": c} for l,c in top10_del],
    "top10_locations_failures": [{"location": l, "count": c} for l,c in top10_fail],
    "top10_locations_shipping_cost": [{"location": l, "cost": round(c,2)} for l,c in top10_ship],
    "top10_locations_revenue": [{"location": l, "revenue": round(c,2)} for l,c in top10_rev],
    "top10_suppliers": [{"supplier": s, "delivered": supp_del.get(s,0), "failed": supp_fail.get(s,0), "total_qty": round(supp_qty.get(s,0),0), "revenue": round(supp_rev.get(s,0),2)} for s,c in top10_supp],
    "categories": cat_data,
    "monthly_trend": month_data,
    "avg_lead_time_by_location": [{"location": l, "avg_days": d} for l,d in top10_lead],
    "status_distribution": [{"status": s, "count": c} for s,c in sorted(status_dist.items(), key=lambda x: -x[1])],
    "total_orders": len(rows),
    "total_delivered": sum(loc_del.values()),
    "total_failed": sum(loc_fail.values()),
    "total_shipping_cost": round(sum(loc_ship.values()),2),
    "total_revenue": round(sum(loc_rev.values()),2),
}

out = r"E:\CSV FILES\SupplyChainDashboard\dashboard_data.json"
os.makedirs(os.path.dirname(out), exist_ok=True)
with open(out, 'w') as f:
    json.dump(data, f, indent=2)

print(f"Saved to {out}")
print(f"Total orders: {data['total_orders']}")
print(f"Delivered: {data['total_delivered']}")
print(f"Failed: {data['total_failed']}")
print(f"Shipping: BDT {data['total_shipping_cost']:,.0f}")
print(f"Revenue: BDT {data['total_revenue']:,.0f}")
print(f"Top loc deliveries: {top10_del[:3]}")
print(f"Top loc failures: {top10_fail[:3]}")
print(f"Top shipping: {top10_ship[:3]}")
print(f"Top suppliers: {[(s,c) for s,c in top10_supp[:3]]}")
print(f"Categories: {[(c['name'],c['deliveries']) for c in cat_data[:3]]}")
print(f"Status: {[(s['status'],s['count']) for s in data['status_distribution'][:5]]}")
