/* Rebuilds Tools/map.json: coastlines and town positions for the Places map.
   Only needed when new places are added. Run from a folder where these are installed:
     npm i us-atlas world-atlas topojson-client topojson-simplify all-the-cities
     node /path/to/Tools/make_map.mjs /path/to/repo
   A town is placed by its own coordinates, else by the centre of its county. Anything vaguer is left off the map. */
import {createRequire} from 'module';import fs from 'fs';import path from 'path';
const require=createRequire(path.join(process.cwd(),'x.js'));
const {feature,mesh}=require('topojson-client');const {presimplify,simplify}=require('topojson-simplify');
const cities=require('all-the-cities');const root=process.argv[2];
const html=fs.readFileSync(root+'/Tools/viewer.html','utf8');
const COUNTRY=eval(html.match(/const COUNTRY=(\/.*?\/[a-z]*)/)[1]);
const grab=re=>html.match(re)[0];const norm=x=>(x||'').normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase();
const placeParts=new Function('COUNTRY','norm',grab(/const NOPLACE=[\s\S]*?function placeParts[\s\S]*?\n  return \{town.*?\}\}/)+';return placeParts')(COUNTRY,norm);
// csv
const rows=[];{const t=fs.readFileSync(root+'/Tables/Events.csv','utf8').replace(/^\uFEFF/,'');let r=[''],q=false;for(let i=0;i<t.length;i++){const c=t[i];if(q){if(c==='"'){if(t[i+1]==='"'){r[r.length-1]+='"';i++}else q=false}else r[r.length-1]+=c}else if(c==='"')q=true;else if(c===',')r.push('');else if(c==='\n'){rows.push(r);r=['']}else if(c!=='\r')r[r.length-1]+=c}}
const pi=rows[0].indexOf('place');const places=[...new Set(rows.slice(1).map(r=>r[pi]).filter(Boolean))];
const ST={Alabama:'AL',Arkansas:'AR',Arizona:'AZ',California:'CA',Colorado:'CO',Connecticut:'CT',Delaware:'DE',Florida:'FL',Georgia:'GA',Iowa:'IA',Idaho:'ID',Illinois:'IL',Indiana:'IN',Kansas:'KS',Kentucky:'KY',Louisiana:'LA',Massachusetts:'MA',Maryland:'MD',Maine:'ME',Michigan:'MI',Minnesota:'MN',Missouri:'MO',Mississippi:'MS',Montana:'MT','North Carolina':'NC','North Dakota':'ND',Nebraska:'NE','New Hampshire':'NH','New Jersey':'NJ','New Mexico':'NM',Nevada:'NV','New York':'NY',Ohio:'OH',Oklahoma:'OK',Oregon:'OR',Pennsylvania:'PA','Rhode Island':'RI','South Carolina':'SC','South Dakota':'SD',Tennessee:'TN',Texas:'TX',Utah:'UT',Virginia:'VA',Vermont:'VT',Washington:'WA',Wisconsin:'WI','West Virginia':'WV',Wyoming:'WY','District of Columbia':'DC'};
const FIPS={AL:'01',AZ:'04',AR:'05',CA:'06',CO:'08',CT:'09',DE:'10',DC:'11',FL:'12',GA:'13',ID:'16',IL:'17',IN:'18',IA:'19',KS:'20',KY:'21',LA:'22',ME:'23',MD:'24',MA:'25',MI:'26',MN:'27',MS:'28',MO:'29',MT:'30',NE:'31',NV:'32',NH:'33',NJ:'34',NM:'35',NY:'36',NC:'37',ND:'38',OH:'39',OK:'40',OR:'41',PA:'42',RI:'44',SC:'45',SD:'46',TN:'47',TX:'48',UT:'49',VT:'50',VA:'51',WA:'53',WV:'54',WI:'55',WY:'56'};
const n=s=>s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().replace(/[’']/g,"'").trim();
const by=new Map();for(const c of cities){for(const k of new Set([c.name]))( by.get(n(k))||by.set(n(k),[]).get(n(k))).push(c)}
const cty=require('us-atlas/counties-10m.json');const cc=new Map();
for(const f of feature(cty,cty.objects.counties).features){let b=[1e9,1e9,-1e9,-1e9];(function w(a){if(typeof a[0]==='number'){b=[Math.min(b[0],a[0]),Math.min(b[1],a[1]),Math.max(b[2],a[0]),Math.max(b[3],a[1])]}else a.forEach(w)})(f.geometry.coordinates);cc.set(f.id.slice(0,2)+n(f.properties.name),[(b[0]+b[2])/2,(b[1]+b[3])/2])}
// small places and historic names that the gazetteer lacks, [lon, lat]
const HAND=JSON.parse(fs.readFileSync(root+'/Tools/map_places.json','utf8'));
const towns={},miss=new Map();
for(const pl of places){const pp=placeParts(pl);if(!pp)continue;const key=pp.region+'|'+pp.town;if(towns[key])continue;
  const parts=pl.split(',').map(x=>x.replace(/\(.*?\)/g,'').trim());let hit=HAND[key]||null;
  const st=ST[pp.region]||parts.map(p=>ST[p]).find(Boolean);
  const clean=pp.town.replace(/^(near|from|of|at) /i,'').replace(/ (area|township|village|city)$/i,'');
  if(!hit&&st&&pp.town!==pp.region){const c=[...(by.get(n(pp.town))||[]),...(by.get(n(clean))||[])].filter(c=>c.country==='US'&&c.adminCode===st).sort((a,b)=>b.population-a.population)[0];if(c)hit=c.loc.coordinates;
    if(!hit)for(const p of parts){const m=p.match(/^(.+?) (?:County|Co\.?)$/i);const k=m&&cc.get(FIPS[st]+n(m[1].replace(/^near /i,'')));if(k){hit=k;break}}}
  if(!hit&&!st){const R=pp.region.toLowerCase();const C=/sicil|calabr|ital|lazio|molise/.test(n(pl))?['IT']:/ireland|county (cork|mayo|clare|kerry|tyrone)/.test(n(pl))?['IE','GB']:/england|shire|essex|suffolk|scotland|kent|norfolk|wales/.test(n(pl))?['GB']:/german|bavaria|baden|prussia/.test(n(pl))?['DE']:/ontario|canada|quebec|nova scotia/.test(n(pl))?['CA']:null;
    if(C){const c=[...(by.get(n(pp.town))||[]),...(by.get(n(clean))||[])].filter(c=>C.includes(c.country)).sort((a,b)=>b.population-a.population)[0];if(c)hit=c.loc.coordinates}}
  if(hit)towns[key]=hit.map(x=>+x.toFixed(3));else miss.set(key,pl)}
if(process.argv.includes('--missing')){console.log(Object.keys(towns).length,'placed',miss.size,'missing');for(const [k,v] of miss)console.log(k,'<=',v)}
// outlines, Mercator, x = lon, y = -degrees of Mercator latitude
const my=lat=>-(180/Math.PI)*Math.log(Math.tan(Math.PI/4+Math.max(-84,Math.min(84,lat))*Math.PI/360));
const P=(rings,d,box)=>rings.map(r=>{if(box&&!r.some(([x,y])=>x>box[0]&&x<box[2]&&y>box[1]&&y<box[3]))return'';let out='',lx,ly;for(const [x,y] of r){const a=+x.toFixed(d),b=+my(y).toFixed(d);if(a===lx&&b===ly)continue;out+=(out?'L':'M')+a+','+b;lx=a;ly=b}return (out.match(/L/g)||[]).length>2?out:''}).join('');
const ringsOf=g=>g.type==='Polygon'?g.coordinates:g.type==='MultiPolygon'?g.coordinates.flat():[];
const uncut=r=>Math.max(...r.map(p=>p[0]))-Math.min(...r.map(p=>p[0]))>200?r.filter(p=>p[0]>-100):r;
const simp=(t,w)=>simplify(presimplify(t),w);
const us=simp(require('us-atlas/states-10m.json'),0.0009);const keep=new Set(['02','15','60','66','69','72','78']);
const land=ringsOf({type:'MultiPolygon',coordinates:feature(us,{type:'GeometryCollection',geometries:us.objects.states.geometries.filter(g=>!keep.has(g.id))}).features.flatMap(f=>f.geometry.type==='Polygon'?[f.geometry.coordinates]:f.geometry.coordinates)});
const borders=mesh(us,{type:'GeometryCollection',geometries:us.objects.states.geometries.filter(g=>!keep.has(g.id))},(a,b)=>a!==b).coordinates;
const w10=simp(require('world-atlas/countries-10m.json'),0.0012);const near=feature(w10,w10.objects.countries).features.filter(f=>['826','372','380'].includes(f.id)).flatMap(f=>ringsOf(f.geometry));
const w=simp(require('world-atlas/countries-50m.json'),0.02);const box=[-140,5,45,66];const far=feature(w,w.objects.countries).features.filter(f=>!['826','372','380','840'].includes(f.id)&&f.id!=='010').flatMap(f=>ringsOf(f.geometry)).map(uncut);
const lines=ls=>ls.map(r=>{let o='',lx,ly;for(const [x,y] of r){const a=+x.toFixed(2),b=+my(y).toFixed(2);if(a===lx&&b===ly)continue;o+=(o?'L':'M')+a+','+b;lx=a;ly=b}return o}).join('');
const T={};for(const [k,[x,y]] of Object.entries(towns))T[k]=[x,+my(y).toFixed(3)];
fs.writeFileSync(root+'/Tools/map.json',JSON.stringify({far:P(far,1,box),near:P(near,2),us:P(land,2),borders:lines(borders),towns:T}));
console.log('map.json',Math.round(fs.statSync(root+'/Tools/map.json').size/1024)+' KB',Object.keys(T).length,'towns');
