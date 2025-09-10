import axios from 'axios';


const API = axios.create({ baseURL: process.env.REACT_APP_API_BASE || 'http://localhost:5000' });


export const fetchSummary = (params) => API.get('/api/summary', { params }).then(r => r.data);
export const fetchSales = (params) => API.get('/api/sales', { params }).then(r => r.data);


export default API;