// Loopback service for a same-origin reverse proxy. Node >=20.
import {createServer} from 'node:http'
import {indiaRail} from './india-rail.mjs'
import {mobility} from './mobility.mjs'
const routes=new Map([['/api/india-rail',indiaRail],['/api/mobility',mobility]])
let count=0,minute=0
createServer(async(req,res)=>{
  try{
    const route=routes.get(new URL(req.url,'http://localhost').pathname)
    if(!route){res.writeHead(404);res.end();return}
    const bucket=Math.floor(Date.now()/60000)
    if(bucket!==minute){minute=bucket;count=0}
    if(++count>60){res.writeHead(429);res.end();return}
    await route(req,res)
  }catch{if(!res.headersSent)res.writeHead(502);res.end()}
}).listen(Number(process.env.WAYAROO_RAIL_PORT||8791),'127.0.0.1')
