const get=id=>document.getElementById(id)
const phrases={
 en:'Live vehicles|Bus|Train|Unavailable|Find connections|Coach order|Train number|Boarding station|Show coaches|Platform|Estimated delay (min)|Transfer time (min)|After delay (min)|Minimum (min)|Time available|Delay unknown|Tight connection|No connecting trains found|Checking…|Confirm the platform and coach order at the station.|Scheduled times in India. Delay estimates can change.|Show map|Hide map|From|To|Boarding date|Find trains|Swap|India rail planner|Scheduled|Data via RailRadar|Journey date|Search direct trains|No recent positions',
 hi:'लाइव वाहन|बस|ट्रेन|उपलब्ध नहीं|कनेक्शन खोजें|कोच क्रम|ट्रेन नंबर|चढ़ने का स्टेशन|कोच देखें|प्लेटफ़ॉर्म|अनुमानित देरी (मिनट)|ट्रेन बदलने का समय (मिनट)|देरी के बाद (मिनट)|न्यूनतम (मिनट)|पर्याप्त समय|देरी अज्ञात|समय कम है|कनेक्शन नहीं मिला|खोज जारी है…|स्टेशन पर प्लेटफ़ॉर्म और कोच क्रम की पुष्टि करें।|समय भारतीय मानक समय में है। देरी बदल सकती है।|नक्शा दिखाएँ|नक्शा बंद करें|से|तक|यात्रा की तारीख|ट्रेन खोजें|बदलें|भारत रेल यात्रा|निर्धारित|डेटा RailRadar से|यात्रा की तारीख|सीधी ट्रेन खोजें|हाल की स्थिति नहीं मिली',
 pa:'ਲਾਈਵ ਵਾਹਨ|ਬੱਸ|ਰੇਲਗੱਡੀ|ਉਪਲਬਧ ਨਹੀਂ|ਜੋੜ ਲੱਭੋ|ਡੱਬਿਆਂ ਦਾ ਕ੍ਰਮ|ਰੇਲ ਨੰਬਰ|ਚੜ੍ਹਨ ਦਾ ਸਟੇਸ਼ਨ|ਡੱਬੇ ਵੇਖੋ|ਪਲੇਟਫਾਰਮ|ਅਨੁਮਾਨਿਤ ਦੇਰੀ (ਮਿੰਟ)|ਗੱਡੀ ਬਦਲਣ ਦਾ ਸਮਾਂ (ਮਿੰਟ)|ਦੇਰੀ ਤੋਂ ਬਾਅਦ (ਮਿੰਟ)|ਘੱਟੋ-ਘੱਟ (ਮਿੰਟ)|ਕਾਫ਼ੀ ਸਮਾਂ|ਦੇਰੀ ਅਣਜਾਣ|ਸਮਾਂ ਘੱਟ ਹੈ|ਕੋਈ ਜੋੜ ਨਹੀਂ ਮਿਲਿਆ|ਖੋਜ ਜਾਰੀ ਹੈ…|ਸਟੇਸ਼ਨ ਉੱਤੇ ਪਲੇਟਫਾਰਮ ਅਤੇ ਡੱਬਿਆਂ ਦੇ ਕ੍ਰਮ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ।|ਸਮਾਂ ਭਾਰਤੀ ਮਿਆਰੀ ਸਮੇਂ ਅਨੁਸਾਰ ਹੈ। ਦੇਰੀ ਬਦਲ ਸਕਦੀ ਹੈ।|ਨਕਸ਼ਾ ਵੇਖੋ|ਨਕਸ਼ਾ ਬੰਦ ਕਰੋ|ਤੋਂ|ਤੱਕ|ਯਾਤਰਾ ਦੀ ਮਿਤੀ|ਗੱਡੀ ਲੱਭੋ|ਬਦਲੋ|ਭਾਰਤ ਰੇਲ ਯਾਤਰਾ|ਨਿਰਧਾਰਤ|ਡਾਟਾ RailRadar ਤੋਂ|ਯਾਤਰਾ ਦੀ ਮਿਤੀ|ਸਿੱਧੀ ਗੱਡੀ ਲੱਭੋ|ਤਾਜ਼ਾ ਸਥਿਤੀ ਨਹੀਂ ਮਿਲੀ',
 zh:'实时车辆|公交车|火车|暂不可用|查询换乘|车厢顺序|车次|上车站|查看车厢|站台|预计晚点（分钟）|换乘时间（分钟）|晚点后剩余（分钟）|最短预留（分钟）|时间充足|晚点未知|换乘时间紧张|未找到换乘方案|查询中…|请在车站确认站台和车厢顺序。|印度当地计划时间，预计晚点可能变化。|显示地图|关闭地图|出发站|到达站|乘车日期|查询列车|交换|印度铁路出行|计划时间|数据来自 RailRadar|旅行日期|查询直达列车|暂无最新位置'
}
let words,plans,formation,map,layer,timer,tracking=false,points={},fit=true,revision=0
function language(){
 words=phrases[get('language').value].split('|')
 document.querySelectorAll('[data-word]').forEach(e=>e.textContent=words[e.dataset.word])
 get('toggle').textContent=words[tracking?22:21]
 drawTrips()
 drawCoaches()
 if(tracking)paint()
}
function node(tag,text){
 const e=document.createElement(tag)
 e.textContent=text
 return e
}
async function api(params){
 const res=await fetch('/api/mobility?'+new URLSearchParams(params),{signal:AbortSignal.timeout(12000)})
 if(!res.ok)throw Error()
 return res.json()
}
function drawTrips(){
 const dest=get('trips')
 dest.replaceChildren()
 if(!Array.isArray(plans)){dest.textContent=words[plans]||'';return}
 if(!plans.length)dest.textContent=words[17]
 for(const p of plans){
  const item=node('article','')
  item.append(node('strong',words[14+p.risk]))
  for(const [index,l] of p.legs.entries()){
   if(index)item.append(node('p',words[11]+' '+p.gap+' · '+words[12]+' '+(p.remaining??'?')+' · '+words[13]+' '+p.buffer))
   const coach=node('button',words[5]+' · '+l.number)
   coach.onclick=()=>{
    get('trainNo').value=l.number
    get('stopCode').value=l.from
    get('coachForm').requestSubmit()
    get('coachForm').scrollIntoView()
   }
   item.append(node('b',l.number+' '+l.name),node('div',l.from+' '+l.start+' → '+l.to+' '+l.end),
    node('div',words[10]+' '+(l.delay??'?')),coach)
  }
  dest.append(item)
 }
}
let tripId=0,coachId=0
function clearTrips(){tripId++;plans=undefined;drawTrips()}
get('search').addEventListener('input',clearTrips)
get('swap').addEventListener('click',clearTrips)
get('connect').onclick=async()=>{
 const id=++tripId
 plans=18;drawTrips()
 const q=new URLSearchParams(location.search)
 const result=await api({kind:'connect',from:q.get('from'),to:q.get('to'),date:q.get('date')}).catch(()=>3)
 if(id===tripId){plans=result;drawTrips()}
}
function drawCoaches(){
 const dest=get('formation')
 dest.replaceChildren()
 if(!formation?.coaches){dest.textContent=words[formation]||'';return}
 dest.append(node('strong',words[9]+' '+formation.platform))
 for(const [pos,code] of formation.coaches)dest.append(node('span',pos+' · '+code))
}
get('coachForm').oninput=()=>{coachId++;formation=undefined;drawCoaches()}
get('coachForm').onsubmit=async e=>{
 e.preventDefault()
 const id=++coachId
 formation=18;drawCoaches()
 const result=await api({kind:'coach',number:get('trainNo').value,from:get('stopCode').value.toUpperCase()}).catch(()=>3)
 if(id===coachId){formation=result;drawCoaches()}
}
function paint(){
 layer?.clearLayers()
 const bounds=[],status=[]
 for(const [mode,label,color] of [['BUS',words[1],'#1562c0'],['TRAIN',words[2],'#b03714']]){
  if(!get(mode).checked)continue
  const fresh=points[mode]?.filter(v=>Date.now()-v.stamp<=90000&&v.stamp<=Date.now())
  status.push(label+' · '+(fresh?fresh.length||words[33]:words[3]))
  for(const v of fresh||[]){
   const pos=[v.lat,v.lon]
   bounds.push(pos)
   const time=new Date(v.stamp).toLocaleTimeString('en-IN',{timeZone:'Asia/Kolkata'})
   if(layer)L.circleMarker(pos,{color:'white',weight:1,fillColor:color,fillOpacity:1,radius:7})
    .bindPopup(node('div',label+' '+v.label+' · '+time+' IST')).addTo(layer)
  }
 }
 get('fleet').textContent=map?status.join(' / '):words[3]
 if(fit&&bounds.length&&map){map.fitBounds(bounds,{maxZoom:15,padding:[20,20]});fit=false}
}
async function refresh(){
 const id=++revision
 clearTimeout(timer)
 if(!tracking||document.hidden)return
 paint()
 const data=await api({kind:'vehicles'}).catch(()=>({}))
 if(id!==revision)return
 points=data
 paint()
 timer=setTimeout(refresh,30000)
}
get('toggle').onclick=()=>{
 tracking=!tracking
 get('canvas').hidden=!tracking
 get('toggle').textContent=words[tracking?22:21]
 if(tracking&&window.L&&!map){
  map=L.map('canvas').setView([29.8,76.5],7)
  L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png',{maxZoom:19,attribution:'© <a href="https://www.openstreetmap.org/copyright">OpenStreetMap contributors</a>'}).addTo(map)
  layer=L.layerGroup().addTo(map)
 }
 if(tracking){map?.invalidateSize();fit=true}else{points={};layer?.clearLayers();get('fleet').textContent=''}
 refresh()
}
for(const mode of ['BUS','TRAIN'])get(mode).onchange=()=>{fit=true;if(tracking)paint()}
document.addEventListener('visibilitychange',refresh)
get('language').onchange=language
language()