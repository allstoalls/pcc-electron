import test from 'node:test'
import assert from 'node:assert/strict'
import {createServer} from 'node:http'
import {once} from 'node:events'
import {withDesktopSession} from '../desktop/owned-session.mjs'

test('only a granted relative path on the owned child receives its cookie',async()=>{
 const received=[]
 const server=createServer((req,res)=>{
  received.push([req.url,req.headers.cookie])
  if(req.url==='/redirect')res.writeHead(302,{location:'/other'})
  else res.setHeader('set-cookie','unrelated=x')
  res.end('ok')
 })
 server.listen(0,'127.0.0.1')
 await once(server,'listening')
 const origin='http://127.0.0.1:'+server.address().port
 let stops=0,closed
 const child={async start(){return {url:origin+'/',authenticationCookie:'local=unit'}},async stop(){stops++}}
 try{
  await withDesktopSession(child,(_,path)=>path==='/ok'||path==='/redirect',async session=>{
   closed=session
   assert.deepEqual(await session.post('/ok','{}'),{status:200,body:'ok'})
   for(const path of ['/other','//other/ok','/a/../ok','http://example.org/','/ok?data','/%2e/ok'])
    await assert.rejects(session.post(path,'{}'),/Unbound/)
   await assert.rejects(session.post('/redirect','{}'))
   await assert.rejects(session.post('/ok','{}',AbortSignal.abort()))
  })
  await assert.rejects(closed.post('/ok','{}'),/closed/)
  assert.equal(stops,1)
  assert.deepEqual(received,[['/ok','local=unit'],['/redirect','local=unit']])
 }finally{server.closeAllConnections();server.close()}
})

test('startup exceptions and remote startup URLs release the child',async()=>{
 for(const fail of [true,false]){
  let stopped=0
  const child={async start(){if(fail)throw Error('unavailable');return {url:'http://invalid.test:81/',authenticationCookie:'test=x'}},
   async stop(){stopped++}}
  await assert.rejects(withDesktopSession(child,()=>true,()=>assert.fail()),/unavailable|Invalid/)
  assert.equal(stopped,1)
 }
})
