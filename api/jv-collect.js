const origins=new Set(["https://meuritmo.net","https://www.meuritmo.net","https://justjao1.vercel.app","https://jvdevbr.vercel.app","https://jvsoftdev.vercel.app","https://joaovictorsilva.vercel.app","https://joaovictorsilvadev.vercel.app","https://jv-software-portfolio.vercel.app","https://forma-training-three.vercel.app","https://portfolio-suite-jv.vercel.app","https://imovel-em-dia-portfolio.vercel.app","https://portfolio-lab-jv.vercel.app","https://vitrine-demonstracoes-sc.vercel.app"]);
const contactHosts=new Set(["justjao1.vercel.app","jvdevbr.vercel.app","jvsoftdev.vercel.app","joaovictorsilva.vercel.app","joaovictorsilvadev.vercel.app","jv-software-portfolio.vercel.app"]);
module.exports=async(req,res)=>{
const origin=req.headers.origin||"";if(!origins.has(origin))return res.status(403).json({ok:false});
res.setHeader("Access-Control-Allow-Origin",origin);res.setHeader("Vary","Origin");res.setHeader("Access-Control-Allow-Methods","POST, OPTIONS");res.setHeader("Access-Control-Allow-Headers","content-type");res.setHeader("Cache-Control","no-store");
if(req.method==="OPTIONS")return res.status(204).end();if(req.method!=="POST")return res.status(405).json({ok:false});
try{let raw=req.body;if(typeof raw!=="string")raw=JSON.stringify(raw);if(!raw||raw.length>6000)return res.status(413).json({ok:false});
const x=JSON.parse(raw),key=process.env.JV_ANALYTICS_PROXY_KEY;if(!key)return res.status(503).json({ok:false});
const host=new URL(origin).hostname,base="https://cicqpnzkucnjribzduwq.supabase.co/functions/v1/";
let response;
if(x.action==="contact"){if(!contactHosts.has(host)||x.consent!==true||req.headers.host!==host)return res.status(400).json({ok:false});
response=await fetch(base+"jv-analytics-contact-submit",{method:"POST",headers:{"Content-Type":"application/json","x-jv-proxy-key":key},body:JSON.stringify({...x,host})});
}else{
if(x.consent!==true||raw.length>2048||req.headers["sec-gpc"]==="1"||req.headers.dnt==="1")return res.status(400).json({ok:false});
const headers={"Content-Type":"text/plain","Origin":origin,"x-jv-proxy-key":key,"x-jv-user-agent":String(req.headers["user-agent"]||"").slice(0,500)};
if(x.geoConsent===true){for(const [from,to] of [["x-vercel-ip-country","x-jv-country"],["x-vercel-ip-country-region","x-jv-region"],["x-vercel-ip-city","x-jv-city"]]){const v=req.headers[from];if(typeof v==="string"&&v.length<300)headers[to]=v}}
response=await fetch(base+"jv-analytics-collect",{method:"POST",headers,body:raw});
}
return res.status(response.status).json({ok:response.ok});
}catch{return res.status(503).json({ok:false})}
};