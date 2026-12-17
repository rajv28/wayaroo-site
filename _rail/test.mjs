import {indiaRail} from './india-rail.mjs'
import assert from 'node:assert/strict'
import {readFileSync} from 'node:fs'
import vm from 'node:vm'
const check=async(url,status)=>indiaRail({method:'GET',url},{writeHead:s=>assert.equal(s,status),end:()=>{}})
const route='/?from=LDH&to=NDLS&date='
await check(route+'2026-02-30',400)
delete process.env.RAILRADAR_API_KEY
await check(route+'2030-01-01',503)
process.env.RAILRADAR_API_KEY='fixture'
global.fetch=async url=>{
 assert.match(url,/between\/LDH\/NDLS\?date=/)
 const train=(number,departure,arrival,duration)=>({train:{number,name:'Example'},from:{code:'LDH',departure},to:{code:'NDLS',arrival},duration})
 return Response.json({success:true,data:{trains:[train('00001','23:30','01:30',120),train('00002','08:00','11:00',180)]}})
}


const page=readFileSync(new URL('../india-rail.html',import.meta.url),'utf8')
class Element {
  value=''
  children=[]
  append(...items){this.children.push(...items)}
  replaceChildren(...items){this.children=items}
  requestSubmit(){this.pending=this.onsubmit({preventDefault(){}})}
}
const fields=Object.fromEntries([...page.matchAll(/ id="(.*?)"/g)].map(m=>[m[1],new Element()]))
const context={document:{getElementById:k=>fields[k],createElement:()=>new Element()},Option:Element,
  location:{hash:'#from=ldh&to=ndls',pathname:'/india-rail.html'}, history:{replaceState(){}},
  AbortController,URLSearchParams,setTimeout,clearTimeout,
  fetch:async url=>{
   let status,body
   await indiaRail({url,method:'GET'},{writeHead:s=>status=s,end:b=>body=b})
   return new Response(body,{status})
  }}
fields.sort.value='leave'
vm.runInNewContext(page.split('<script>')[1].split('</script>')[0],context)
await fields.search.pending
assert.equal(fields.cards.children.length,2)
assert.match(fields.cards.children[0].children[0].textContent,/00002/)
fields.sort.value='duration'
fields.sort.onchange()
assert.match(fields.cards.children[0].children[1].textContent,/\+1d/)
assert.equal(fields.external.href,'https://railradar.in/between#from=ldh&to=ndls')
fields.swap.onclick()
assert.equal(fields.origin.value,'ndls')
fields.destination.value='NDLS'
fields.search.requestSubmit()
assert.ok(fields.error.textContent)
fields.destination.value='Ludhiana'
global.fetch=async()=>Response.json({success:true,data:{trains:[]}})
fields.search.requestSubmit()
await fields.search.pending
assert.match(fields.notice.textContent,/No direct/)
delete process.env.RAILRADAR_API_KEY
fields.search.requestSubmit()
await fields.search.pending
assert.match(fields.notice.textContent,/unavailable/)
assert.match(fields.external.href,/from=ndls&to=ldh/)

console.log('Rail planner checks passed')
