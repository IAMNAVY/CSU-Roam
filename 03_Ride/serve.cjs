const http=require('node:http'), fs=require('node:fs'), path=require('node:path')
const root=path.resolve(__dirname,'../docs'), port=Number(process.argv[2]||8765)
const types={'.html':'text/html; charset=utf-8','.css':'text/css','.js':'text/javascript','.mjs':'text/javascript','.jpg':'image/jpeg','.json':'application/json','.svg':'image/svg+xml','.bin':'application/octet-stream'}
const server=http.createServer((req,res)=>{
 const out=(n,m)=>{res.writeHead(n,{'content-type':'text/plain; charset=utf-8'});res.end(m)}
 try {
  if(!['GET','HEAD'].includes(req.method))return out(405,'Method not allowed')
  let u=decodeURIComponent(new URL(req.url,'http://localhost').pathname)
  if(u==='/')u='/index.html'
  const file=path.resolve(root,'.'+u)
  if(!file.startsWith(root+path.sep)||file.includes('\0')||!fs.existsSync(file)||!fs.statSync(file).isFile())return out(404,'Not found')
  const stat=fs.statSync(file)
  res.writeHead(200,{'Content-Type':types[path.extname(file)]||'application/octet-stream','Cache-Control':'no-cache','Content-Length':stat.size,'X-Content-Type-Options':'nosniff'})
  if(req.method==='HEAD')return res.end()
  fs.createReadStream(file).on('error',()=>res.destroy()).pipe(res)
 }catch(e){out(400,'Bad request')}
})
server.on('error',e=>{console.error(e.message);process.exit(1)})
server.listen(port,'127.0.0.1',()=>console.log('http://127.0.0.1:'+port+'/'))
