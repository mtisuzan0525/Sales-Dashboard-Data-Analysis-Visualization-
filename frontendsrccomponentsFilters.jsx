import React from 'react';


export default function Filters({filters, setFilters}){
return (
<div className="filters">
<label>
Start:
<input type="date" value={filters.start_date} onChange={e => setFilters({...filters, start_date: e.target.value})} />
</label>
<label>
End:
<input type="date" value={filters.end_date} onChange={e => setFilters({...filters, end_date: e.target.value})} />
</label>
<button onClick={() => setFilters({start_date:'', end_date:''})}>Clear</button>
</div>
)
}