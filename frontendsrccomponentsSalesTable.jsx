import React from 'react';


export default function SalesTable({rows}){
return (
<div className="sales-table">
<table>
<thead>
<tr>
<th>Order ID</th>
<th>Date</th>
<th>Customer</th>
<th>Region</th>
<th>Product</th>
<th>Qty</th>
<th>Sales</th>
</tr>
</thead>
<tbody>
{rows.map(r => (
<tr key={r.order_id}>
<td>{r.order_id}</td>
<td>{r.order_date}</td>
<td>{r.customer}</td>
<td>{r.region}</td>
<td>{r.product}</td>
<td>{r.quantity}</td>
<td>{r.sales_amount}</td>
</tr>
))}
</tbody>
</table>
</div>
)
}