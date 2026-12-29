import test from 'node:test'
import assert from 'node:assert/strict'
import {Readable,Writable} from 'node:stream'
import {serveDocument} from '../desktop/document-channel.mjs'

function packet(op,id,path='',body=''){
 const data=Buffer.alloc(16+2*(path.length+body.length))
 ;[op,id,path.length,body.length].forEach((v,k)=>data.writeUInt32LE(v,4*k))
 data.write(path+body,16,'utf16le')
 return data
}
function sink(rows){
 return new Writable({write(bytes,encoding,next){
  assert.equal(bytes.readUInt32LE(4)*2,bytes.length-8)
  rows.push([bytes.readUInt32LE(0),bytes.toString('utf16le',8)]);next()
 }})
}

test('partial packets, back-to-back frames and code units retain ordering',async()=>{
 const sample='你好🐳\ud800', rows=[]
 let sent,closed=0
 const session={
  post:async (path,body)=>({status:200,body:path+body}),
  connect:async()=>({send(text){sent=text},receive:async()=>({kind:'message',text:sent}),close(){closed++}})
 }
 const bytes=Buffer.concat([packet(1,0,'/query',sample),packet(2,1,'/socket'),packet(3,1,'',sample),
  packet(4,1),packet(5,1),packet(2,2,'/socket')])
 await serveDocument(session,Readable.from([bytes.subarray(0,8),bytes.subarray(8,21),bytes.subarray(21)]),sink(rows))
 assert.deepEqual(rows,[[200,'/query'+sample],[1,''],[1,''],[1,sample],[1,''],[1,'']])
 assert.equal(closed,2)
})
test('malformed, oversized, partial and unowned commands fail closed',async()=>{
 const big=packet(1,0,'/api')
 big.writeUInt32LE(0xffffffff,12)
 for(const bytes of [big,packet(1,0,'/x').subarray(0,17),packet(4,0),packet(5,9),packet(9,1),packet(4,1,'','x')])
  await assert.rejects(serveDocument({},Readable.from([bytes]),sink([])),/Invalid|Truncated|No active/)
})
