// Node 20+, same-origin handler. Only trusted operator feeds configured by the server.
const code=/^[A-Z][A-Z0-9]{0,9}$/
function clock(point,key){
  const time=Date.parse(point.date+'T'+point[key]+':00+05:30')
  if(!Number.isFinite(time)||!code.test(point.code))throw Error('Invalid stop')
  return time/60000
}
export function rank(items,from,to,date){
  const plans=[]
  for(const item of items){
    const legs=item.legs
    if(!Array.isArray(legs)||legs.length!==2)continue
    const [a,b]=legs
    if(a.from.date!==date||a.from.code!==from||b.to.code!==to)continue
    const gap=clock(b.from,'departure')-clock(a.to,'arrival')
    if(gap<0||clock(a.from,'departure')>=clock(a.to,'arrival')||clock(b.from,'departure')>=clock(b.to,'arrival'))continue
    const buffer=a.to.code===b.from.code?60:180
    const delay=l=>l.delayKnown===true&&Number.isFinite(l.expectedDelayMinutes)?Math.max(0,l.expectedDelayMinutes):null
    const remaining=delay(a)===null?null:gap-delay(a)
    const risk=gap<buffer?2:remaining===null?1:remaining<buffer?2:0
    plans.push({gap,buffer,remaining,risk,arrival:clock(b.to,'arrival')+(delay(b)??0),
      legs:legs.map(l=>({number:l.train.number,name:l.train.name,from:l.from.code,to:l.to.code,
        start:l.from.date+' '+l.from.departure,end:l.to.date+' '+l.to.arrival,delay:delay(l)}))})
  }
  return plans.sort((a,b)=>a.risk-b.risk||a.arrival-b.arrival)
}
export function vehicles(feed,mode,now=Date.now()){
  if(!Array.isArray(feed.entity)||feed.header?.incrementality===1||feed.header?.incrementality==='DIFFERENTIAL')throw Error('Full snapshot required')
  return feed.entity.flatMap(e=>{
    const v=e.vehicle,p=v?.position,stamp=Number(v?.timestamp)*1000
    if(e.isDeleted||!Number.isFinite(stamp)||now-stamp>90000||stamp>now||
       !Number.isFinite(p?.latitude)||!Number.isFinite(p?.longitude)||Math.abs(p.latitude)>90||Math.abs(p.longitude)>180)return []
    return [{mode,lat:p.latitude,lon:p.longitude,stamp,label:String(v.trip?.routeId||v.trip?.route_id||v.vehicle?.label||e.id).slice(0,64)}]
  })
}
async function request(url,options){
  const r=await fetch(url,{...options,redirect:'error',signal:AbortSignal.timeout(8000)})
  if(!r.ok)throw Error('Upstream unavailable')
  return r
}
const cache=new Map()
async function fleet(mode){
  const url=process.env[mode+'_GTFS_RT_URL']
  if(!url?.startsWith('https://'))return null
  const cached=cache.get(mode)
  if(cached&&Date.now()-cached.start<30000)return cached.promise
  const promise=(async()=>{
    const token=process.env[mode+'_GTFS_RT_TOKEN']
    const r=await request(url,{headers:token?{Authorization:'Bearer '+token}:{}})
    let data
    if(r.headers.get('content-type')?.includes('json'))data=await r.json()
    else {
      const {default:gtfs}=await import('gtfs-realtime-bindings')
      data=gtfs.transit_realtime.FeedMessage.decode(new Uint8Array(await r.arrayBuffer()))
    }
    return vehicles(data,mode)
  })().catch(()=>null)
  cache.set(mode,{start:Date.now(),promise})
  return promise
}
export async function mobility(req,res){
  function send(status,value={}){
    res.writeHead(status,{'Content-Type':'application/json','Cache-Control':'no-store'})
    res.end(JSON.stringify(value))
  }
  if(req.method!=='GET')return send(405)
  const query=new URL(req.url,'https://localhost').searchParams
  const [kind,from,to,date,number]=['kind','from','to','date','number'].map(k=>query.get(k)||'')
  if(kind==='vehicles'){
    const result={}
    await Promise.all(['BUS','TRAIN'].map(async mode=>{
      const list=await fleet(mode)
      result[mode]=list?.filter(v=>Date.now()-v.stamp<=90000)??null
    }))
    return send(200,result)
  }
  if(!code.test(from))return send(400)
  let path,body
  if(kind==='coach'&&/^\d{5}$/.test(number))path='/trains/'+number+'/coaches/'+from
  else if(kind==='connect'&&code.test(to)&&from!==to&&/^\d{4}-\d\d-\d\d$/.test(date)&&
    Number.isFinite(Date.parse(date))&&new Date(date).toISOString().startsWith(date)){
    path='/journeys/plan'
    body=JSON.stringify({stops:[{station:from},{station:to}],date,maxTransfers:1,minTransferMinutes:60,cityTransferMinutes:180,byCity:false})
  }else return send(400)
  const key=process.env.RAILRADAR_API_KEY
  if(!key)return send(503)
  try{
    const r=await request('https://api.railradar.in/v1'+path,{method:body?'POST':'GET',body,
      headers:{Authorization:'Bearer '+key,'Content-Type':'application/json'}})
    const {success,data}=await r.json()
    if(!success)throw Error()
    if(kind==='connect')return send(200,rank(data.segments[0].plan.itineraries,from,to,date))
    if(data.station.code!==from||String(data.trainNumber)!==number||!data.rake.length)throw Error()
    return send(200,{platform:data.station.platform||'?',coaches:data.rake.map(c=>[c.position,c.code]).sort((a,b)=>a[0]-b[0])})
  }catch{return send(502)}
}