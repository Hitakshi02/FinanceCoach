export const API = process.env.NEXT_PUBLIC_API_URL as string;
export async function getAlerts(){ const r = await fetch(`${API}/alerts`, { cache: "no-store" }); if(!r.ok) throw new Error("fetch alerts"); return r.json(); }
export async function propose(id:number){ const r=await fetch(`${API}/actions/propose/${id}`,{method:"POST"}); if(!r.ok) throw new Error("propose"); return r.json(); }
export async function approve(id:number){ const r=await fetch(`${API}/actions/approve/${id}`,{method:"POST"}); if(!r.ok) throw new Error("approve"); return r.json(); }
export async function executeAction(id:number){ const r=await fetch(`${API}/actions/execute/${id}`,{method:"POST"}); if(!r.ok) throw new Error("execute"); return r.json(); }