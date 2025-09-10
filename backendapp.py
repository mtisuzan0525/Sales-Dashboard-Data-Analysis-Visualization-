from flask import Flask, jsonify, request, send_file
if region:
where.append('region = ?')
params.append(region)
if product:
where.append('product = ?')
params.append(product)


q = 'SELECT * FROM sales'
if where:
q += ' WHERE ' + ' AND '.join(where)


rows = query_db(q, tuple(params))
return jsonify(rows)


@app.route('/api/summary', methods=['GET'])
def summary():
"""Return aggregated summary: sales by month, by region, by product"""
# Optional filters
start = request.args.get('start_date')
end = request.args.get('end_date')


q = 'SELECT * FROM sales'
where = []
params = []
if start:
where.append('order_date >= ?')
params.append(start)
if end:
where.append('order_date <= ?')
params.append(end)
if where:
q += ' WHERE ' + ' AND '.join(where)


import sqlite3
import pandas as pd
conn = sqlite3.connect(DB)
df = pd.read_sql(q, conn, params=params, parse_dates=['order_date'])
conn.close()


if df.empty:
return jsonify({
'by_month': [],
'by_region': [],
'by_product': []
})


# By month
df['month'] = df['order_date'].dt.to_period('M').astype(str)
by_month = df.groupby('month')['sales_amount'].sum().reset_index().to_dict(orient='records')


by_region = df.groupby('region')['sales_amount'].sum().reset_index().to_dict(orient='records')
by_product = df.groupby('product')['sales_amount'].sum().reset_index().to_dict(orient='records')


return jsonify({
'by_month': by_month,
'by_region': by_region,
'by_product': by_product
})


if __name__ == '__main__':
app.run(debug=True, port=5000)