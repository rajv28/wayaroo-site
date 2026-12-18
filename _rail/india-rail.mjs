// Node 20+. Mount behind a same-origin rate limiter at GET /api/india-rail.
// Keep this server and RAILRADAR_API_KEY outside the static website.
export async function indiaRail(req,res) {
  const send=(status,body=[])=>{
    res.writeHead(status,{'Content-Type':'application/json','Cache-Control':'no-store'})
    res.end(JSON.stringify(body))
  }
  if(req.method!=='GET')return send(405)
  const q=new URL(req.url,'https://localhost').searchParams
  const [from,to,date]=['from','to','date'].map(k=>q.get(k)||'')
  if(![from,to].every(v=>/^[A-Z][A-Z0-9]{0,9}$/.test(v))||from===to||
     !/^\d{4}-\d\d-\d\d$/.test(date)||!Number.isFinite(Date.parse(date))||
     new Date(date).toISOString().slice(0,10)!==date)return send(400)
  const key=process.env.RAILRADAR_API_KEY
  if(!key)return send(503)
  try{
    const response=await fetch('https://api.railradar.in/v1/trains/between/'+from+'/'+to+'?date='+date,{
      headers:{Authorization:'Bearer '+key},signal:AbortSignal.timeout(6500),redirect:'error'
    })
    if(response.status===429)return send(429)
    const payload=await response.json()
    if(response.status===404&&payload.error?.code==='STATION_NOT_FOUND')return send(422)
    if(!response.ok||!payload.success||!Array.isArray(payload.data?.trains))return send(502)
    const time=/^([01]\d|2[0-3]):[0-5]\d$/
    const rows=payload.data.trains.map(t=>{
      const {number,name}=t.train,{departure}=t.from,{arrival}=t.to,{duration}=t
      if(t.from.code!==from||t.to.code!==to||!time.test(departure)||!time.test(arrival)||
         !Number.isInteger(duration)||duration<1||!number||!name)throw Error()
      const [h,m]=departure.split(':').map(Number),leave=h*60+m
      return {number,name,departure,arrival,duration,leave,reach:leave+duration}
    })
    return send(200,rows)
  }catch{return send(502)}
}
