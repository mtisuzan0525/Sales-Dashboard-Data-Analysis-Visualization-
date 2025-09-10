import React, { useEffect, useState } from 'react';
import { fetchSummary, fetchSales } from '../api';
import { LineChart, Line, XAxis, YAxis, Tooltip, ResponsiveContainer, BarChart, Bar } from 'recharts';
import Filters from './Filters';
import SalesTable from './SalesTable';


export default function Dashboard(){
const [summary, setSummary] = useState({by_month:[], by_region:[], by_product:[]});
const [filters, setFilters] = useState({start_date: '', end_date: ''});
const [salesRows, setSalesRows] = useState([]);


useEffect(()=>{ loadData(); }, [filters]);


async function loadData(){
const data = await fetchSummary(filters);
setSummary(data);
const rows = await fetchSales(filters);
setSalesRows(rows);
}


return (
<div className="dashboard">
<Filters filters={filters} setFilters={setFilters} />


<section className="charts">
<div className="chart-card">
<h3>Sales by Month</h3>
<ResponsiveContainer width="100%" height={250}>
<LineChart data={summary.by_month}>
<XAxis dataKey="month" />
<YAxis />
<Tooltip />
<Line type="monotone" dataKey="sales_amount" stroke="#8884d8" />
</LineChart>
</ResponsiveContainer>
</div>


<div className="chart-card">
<h3>Sales by Region</h3>
<ResponsiveContainer width="100%" height={250}>
<BarChart data={summary.by_region}>
<XAxis dataKey="region" />
<YAxis />
<Tooltip />
<Bar dataKey="sales_amount" />
</BarChart>
</ResponsiveContainer>
</div>
</section>


<section className="table-section">
<h3>Sales Records</h3>
<SalesTable rows={salesRows} />
</section>
</div>
)
}