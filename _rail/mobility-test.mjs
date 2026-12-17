import assert from 'node:assert/strict'
import {vehicles,rank,mobility} from './mobility.mjs'
import vm from 'node:vm'
import {readFileSync} from 'node:fs'
const now=Date.now()
const entity=(age,lat=30)=>({vehicle:{timestamp:Math.floor((now-age)/1000),position:{latitude:lat,longitude:76},trip:{routeId:'A'}}})
const feed={entity:[entity(120000),entity(500),entity(-30000),entity(500,100)]}
assert.equal(vehicles(feed,'BUS',now).length,1)
assert.throws(()=>vehicles({...feed,header:{incrementality:1}},'TRAIN'))
const date='2030-01-01',next='2030-01-02'
function trip(delay,station='UMB'){
 return {legs:[
 {train:{number:'00123'},from:{date,code:'LDH',departure:'22:00'},to:{date,code:'UMB',arrival:'23:40'},delayKnown:delay!==null,expectedDelayMinutes:delay},
 {train:{number:'12345'},from:{date:next,code:station,departure:'01:00'},to:{date:next,code:'NDLS',arrival:'05:30'}}]}
}
const list=rank([trip(45),trip(null),trip(0),trip(0,'DLI')],'LDH','NDLS',date)
assert.deepEqual(list.map(x=>x.risk),[0,1,2,2])
assert.equal(list[2].remaining,35)
assert.equal(list[3].buffer,180)
assert.equal(rank([trip(0)],'LDH','NDLS',next).length,0)
const call=async query=>{
 let status,data
 await mobility({method:'GET',url:'/?'+query},{writeHead:s=>status=s,end:b=>data=JSON.parse(b)})
 return {status,data}
}
delete process.env.RAILRADAR_API_KEY
delete process.env.TRAIN_GTFS_RT_URL
process.env.BUS_GTFS_RT_URL='https://example.invalid/vehicles'
global.fetch=async()=>Response.json(feed)
const result=(await call('kind=vehicles')).data
assert.equal(result.TRAIN,null)
assert.equal(result.BUS.length,1)
const coach='kind=coach&from=LDH&number=00123'
assert.equal((await call(coach)).status,503)
assert.equal((await call('kind=coach&from=LDH&number=bad')).status,400)
process.env.RAILRADAR_API_KEY='example'
global.fetch=async()=>Response.json({success:true,data:{station:{code:'LDH'},trainNumber:'00123',rake:[{position:2,code:'B1'},{position:1,code:'ENG'}]}})
assert.deepEqual((await call(coach)).data.coaches,[[1,'ENG'],[2,'B1']])
global.fetch=async()=>Response.json({success:true,data:{segments:[{plan:{itineraries:[trip(45)]}}]}})
assert.equal((await call('kind=connect&from=LDH&to=NDLS&date='+date)).data[0].risk,2)
const read=p=>readFileSync(new URL('../'+p,import.meta.url),'utf8')
class Element {
 children=[]
 dataset={}
 value='en'
 checked=true
 addEventListener(){}
 append(...items){this.children.push(...items)}
 replaceChildren(){this.children=[]}
}
const fields=Object.fromEntries([...read('india-rail.html').matchAll(/ id="([^"]+)"/g)].map(m=>[m[1],new Element()]))
const context=vm.createContext({document:{getElementById:id=>fields[id],createElement:()=>new Element(),querySelectorAll:()=>[],addEventListener(){}},window:{},URLSearchParams,location:{search:'?from=LDH&to=NDLS&date='+date},AbortSignal,fetch:async()=>Response.json(list)})
vm.runInContext(read('india-mobility.js'),context)
await fields.connect.onclick()
assert.equal(fields.trips.children.length,4)
for(const lang of ['hi','pa','zh','en']){
 fields.language.value=lang
 fields.language.onchange()
 assert.equal(vm.runInContext('words.length',context),34)
 assert.ok(fields.trips.children[0].children[0].textContent)
}
console.log('Mobility checks passed')