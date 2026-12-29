// Dedicated, ordered request/reply pipes. stdout and stderr are never wire
// transports. Strings are counted in UTF-16 code units, including surrogates.
import {once} from 'node:events'
const MAX_UNITS = 4 * 1024 * 1024
const MAX_PATH = 2048

async function* requests(input) {
  let packet = Buffer.alloc(16), used = 0, header = true
  let op, id, path, body
  for await (const chunk of input) {
    let offset = 0
    while (offset < chunk.length) {
      const n = chunk.copy(packet, used, offset, offset + packet.length - used)
      used += n
      offset += n
      if (used !== packet.length) continue
      if (header) {
        op = packet.readUInt32LE(0)
        id = packet.readUInt32LE(4)
        path = packet.readUInt32LE(8)
        body = packet.readUInt32LE(12)
        if (op<1 || op>5 || path>MAX_PATH || body>MAX_UNITS ||
            (op===1)!==(id===0) || (op<=2)!==(path>0) ||
            (op!==1 && op!==3 && body)) throw Error('Invalid desktop message header')
        packet = Buffer.alloc((path+body)*2)
        used = 0
        header = false
        if (packet.length) continue
      }
      yield {op,id,path:packet.toString('utf16le',0,path*2),body:packet.toString('utf16le',path*2)}
      packet = Buffer.alloc(16)
      header = true
      used = 0
    }
  }
  if (used || !header) throw Error('Truncated desktop message')
}

export async function serveDocument(session,input,output) {
  const connections = new Map()
  async function reply(code,text='') {
    if (text.length>MAX_UNITS) throw Error('Desktop response limit exceeded')
    const bytes = Buffer.alloc(8+text.length*2)
    bytes.writeUInt32LE(code,0)
    bytes.writeUInt32LE(text.length,4)
    bytes.write(text,8,'utf16le')
    if (!output.write(bytes)) await once(output,'drain')
  }
  try {
    for await (const {op,id,path,body} of requests(input)) {
      if (op===1) {
        const result=await session.post(path,body)
        await reply(result.status,result.body)
      } else if (op===2) {
        if (connections.size>=16 || connections.has(id)) throw Error('Invalid stream identity')
        const socket=await session.connect(path)
        connections.set(id,socket)
        await reply(1)
      } else {
        const socket=connections.get(id)
        if (!socket) throw Error('No active stream')
        if (op===3) {
          socket.send(body)
          await reply(1)
        } else if (op===4) {
          const event=await socket.receive(35)
          if (event.kind==='close') connections.delete(id)
          await reply({idle:0,message:1,error:2,close:3}[event.kind],event.text)
        } else {
          connections.delete(id)
          socket.close()
          await reply(1)
        }
      }
    }
  } finally {
    for (const socket of connections.values()) socket.close()
    connections.clear()
  }
}
