const el = id => document.getElementById(id);
const select = el('layer');
const status = text => { el('status').textContent = text; };
const pointNote = 'Points are approximate locations. A record alone does not establish contamination or show property boundaries.';
const records = [
  ['psr_point','Priority sites','priority-sites-register-psr'],
  ['vlr_point','Landfills · current and closed','victorian-landfill-register-vlr'],
  ['gqruz_point','Groundwater check areas','check-your-groundwater-cyg-area'],
  ['enviro_audit_point','Environmental audits','environmental-audit-reports'],
  ['epa_licence_point','EPA licences','licence'],
  ['prsa_point','Preliminary risk screens','preliminary-risk-screen-assessmentsprsa']
].map(([id,title,slug]) => [id,title,'epa-victoria-'+slug+'-location-points',10,pointNote]);
const layers = new Map([...records,
  ['tr_rail_infrastructure','Rail infrastructure','vicmap-transport-railway-infrastructure-point',11,'Rail assets, including stations.'],
  ['tr_road_infrastructure','Road infrastructure','vicmap-transport-road-infrastructure-point',14,'Road assets. Check posted restrictions when driving.'],
  ['plan_zone','Planning zones','vicmap-planning-planning-scheme-zone-polygon',14,'Indicative planning zones. Check the current planning scheme.'],
  ['plan_overlay','Planning overlays','vicmap-planning-planning-scheme-overlay-polygon',14,'Several overlays can apply to one property.'],
  ['vic_flood_history_public','Flood history · October 2022','victorian-flood-history-october-2022-event-public',12,'Historical observations from October 2022 only. This layer cannot show current warnings or predict flood risk.']
].map(([id,title,slug,min,note]) => [id,{title,slug,min,note}]));
for (const [id,layer] of layers) select.add(new Option(layer.title,id));
if (!window.L) {
  status('Map unavailable. Use the DataVic link below.');
  throw Error('Leaflet unavailable');
}
const map = L.map('map',{maxBounds:[[-40,140],[-33,151]],minZoom:7,maxZoom:18})
  .setView([-37.815,144.96],11);
L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png',{
  attribution:'© <a href="https://www.openstreetmap.org/copyright">OpenStreetMap contributors</a>'
}).addTo(map);
const fields = ('name feature_type_code zone_description zone_code lga incident_n obs_date flood_obs_ landfill_name operating_status premises_address address suburb issue notice_number permission_activity licence_number status reference_number restricted_uses date_completed data_extracted_on').split(' ');
const features = L.geoJSON(null,{
  style:{color:'#075d62',weight:2,fillOpacity:0.18},
  pointToLayer:(_,ll)=>L.circleMarker(ll,{radius:7,color:'#fff',weight:2,fillColor:'#ac3515',fillOpacity:0.95}),
  onEachFeature(f,marker){
    const box = document.createElement('div');
    const p = f.properties || {};
    box.textContent = fields.filter(k=>String(p[k] ?? '').trim()).map(k=>k.replaceAll('_',' ')+': '+p[k]).join('\n') || f.id;
    marker.bindPopup(box,{autoPan:false});
  }
}).addTo(map);
let active, timer;
function refresh(){
  clearTimeout(timer);
  active?.abort();
  active = null;
  features.clearLayers();
  const id = select.value, layer = layers.get(id);
  el('source').href = 'https://discover.data.vic.gov.au/dataset/'+layer.slug;
  el('note').textContent = layer.note;
  if (map.getZoom()<layer.min) return status('Zoom in to level '+layer.min+' to load this layer.');
  status('Loading records…');
  active = new AbortController();
  const bounds = map.getBounds().toBBoxString();
  timer = setTimeout(()=>load(id,bounds,active),350);
}
async function load(id,bounds,controller){
  const limit = id.startsWith('plan_') || id.startsWith('vic_') ? 40 : 500;
  const params = new URLSearchParams({service:'WFS',version:'2.0.0',request:'GetFeature',
    typeNames:'open-data-platform:'+id,srsName:'EPSG:4326',outputFormat:'application/json',
    count:String(limit),bbox:bounds+',EPSG:4326'});
  const timeout = setTimeout(()=>controller.abort(),25000);
  try {
    const response = await fetch('https://opendata.maps.vic.gov.au/geoserver/wfs?'+params,
      {credentials:'omit',signal:controller.signal});
    if (!response.ok) throw Error('WFS request failed');
    const data = await response.json();
    if(controller!==active || controller.signal.aborted) return;
    if(data.type!=='FeatureCollection'||!Array.isArray(data.features)) throw Error('Invalid WFS response');
    features.addData(data);
    const n = data.features.length;
    const total = Number(data.numberMatched);
    const partial = total>n || (!Number.isFinite(total) && n>=limit);
    status(partial ? 'Showing '+n+(total>n?' of '+total:'')+' records. Zoom in for detail.' :
      n ? n+' records in view' : 'No records returned for this view.');
  } catch {
    if(controller===active){
      features.clearLayers();
      status('Data unavailable. Refresh or open the source dataset.');
    }
  } finally {clearTimeout(timeout);}
}
map.on('moveend',refresh);
select.onchange = refresh;
el('retry').onclick = refresh;
el('west').onclick = ()=>map.setView([-37.884,144.735],15);
el('city').onclick = ()=>map.setView([-37.815,144.963],15);
refresh();
