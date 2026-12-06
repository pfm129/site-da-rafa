const { createServer } = require('node:http')
const { createReadStream, stat } = require('node:fs')
const { resolve, sep, extname } = require('node:path')
const dist = resolve(process.argv[2])
const mime = { '.html':'text/html; charset=utf-8', '.js':'text/javascript; charset=utf-8', '.css':'text/css; charset=utf-8', '.webp':'image/webp', '.woff2':'font/woff2', '.txt':'text/plain; charset=utf-8' }
createServer((req,res)=>{
  let pathname
  try { pathname=decodeURIComponent(new URL(req.url,'http://127.0.0.1').pathname) } catch { res.writeHead(400).end();return }
  const relative=pathname.replace(/^\/presente(?:\/|$)/,'/').replace(/^\/+/,'') || 'index.html'
  const file=resolve(dist,relative)
  if (!file.startsWith(dist+sep)) { res.writeHead(404).end();return }
  stat(file,(error,details)=>{
    if (error || !details.isFile()) { res.writeHead(404).end();return }
    res.writeHead(200,{'Content-Type':mime[extname(file)]||'application/octet-stream','Content-Length':details.size,'Cache-Control':'no-store','X-Content-Type-Options':'nosniff'})
    if (req.method==='HEAD') res.end()
    else createReadStream(file).pipe(res)
  })
}).listen(Number(process.argv[3]),'127.0.0.1')