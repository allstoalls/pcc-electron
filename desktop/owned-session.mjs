/** Only the process owning the child may bind a native service to its endpoint. */
async function ownedEndpoint(child) {
  const {url: address, authenticationCookie} = await child.start()
  const url = new URL(address)
  if (url.protocol !== 'http:' || url.hostname !== '127.0.0.1' || !url.port ||
      url.username || url.password || url.pathname !== '/' || url.search || url.hash ||
      typeof authenticationCookie !== 'string' || !authenticationCookie || /[\r\n]/.test(authenticationCookie)) {
    throw Error('Invalid desktop startup response')
  }
  return {url, authenticationCookie}
}

/** Bind the application's original client in the parent. Consumers receive
 * only the client, without a general transport or the startup handshake. */
export async function withParentService(child, bind, use) {
  try {
    const {url, authenticationCookie} = await ownedEndpoint(child)
    return await use(await bind(url.href, authenticationCookie))
  } finally {
    await child.stop(true)
  }
}

/** A document can request relative resource paths only. */
export async function withDesktopSession(child, allow, use, WebSocket) {
  const sockets = new Set()
  const shutdown = new AbortController()
  try {
    const {url, authenticationCookie} = await ownedEndpoint(child)
    const target = (kind, path) => {
      if (shutdown.signal.aborted) throw Error('Desktop session is closed')
      if (typeof path !== 'string' || !/^\/(?:[a-zA-Z0-9_$.-]+\/)*[a-zA-Z0-9_$.-]+$/.test(path) ||
          path.split('/').some(p=>p==='.'||p==='..') || !allow(kind, path)) throw Error('Unbound desktop route')
      return new URL(path,url)
    }
    async function post(path, text, signal) {
      const address = target('post', path)
      const signals = [shutdown.signal, AbortSignal.timeout(30000)]
      if (signal) signals.push(signal)
      const response = await fetch(address,{
        method:'POST',redirect:'error',signal:AbortSignal.any(signals),
        headers:{'content-type':'application/json',cookie:authenticationCookie},
        body:text
      })
      // Cookies, transport headers and diagnostics stay in the owning process.
      return {status:response.status,body:await response.text()}
    }
    async function connect(path) {
      const address = target('socket', path)
      address.protocol = 'ws:'
      const socket = new WebSocket(address, {
        headers:{cookie:authenticationCookie}, followRedirects:false, handshakeTimeout:10000,
        maxPayload:8*1024*1024, perMessageDeflate:false
      })
      sockets.add(socket)
      const pending = []
      let waiting, ended=false, size=0
      function enqueue(event) {
        if (ended) return
        if (event.kind==='close') ended=true
        if (waiting) {
          const notify=waiting
          waiting=undefined
          notify(event)
        } else {
          size+=event.text?.length ?? 0
          if (size>8*1024*1024 || pending.length>4096) {
            ended=true
            socket.terminate()
            pending.length=0
            pending.push({kind:'close'})
          } else pending.push(event)
        }
      }
      socket.on('error',()=>enqueue({kind:'error'}))
      socket.on('close',()=>{sockets.delete(socket);enqueue({kind:'close'})})
      socket.on('message',(data,binary)=>{
        if (binary) {socket.close(1003);return}
        enqueue({kind:'message',text:data.toString('utf8')})
      })
      await new Promise((resolve,reject)=>{
        const fail=()=>reject(Error('Desktop stream unavailable'))
        socket.once('error',fail)
        socket.once('close',fail)
        socket.once('open',()=>{
          socket.off('error',fail)
          socket.off('close',fail)
          resolve()
        })
      })
      return Object.freeze({
        send(text) {
          if (typeof text!=='string' || ended || shutdown.signal.aborted ||
              socket.readyState!==1) throw Error('Desktop stream unavailable')
          socket.send(text)
        },
        async receive(ms=0) {
          if (waiting) throw Error('Only one stream read may be pending')
          if (pending.length) {
            const event=pending.shift()
            size-=event.text?.length ?? 0
            return event
          }
          if (ended || shutdown.signal.aborted) return {kind:'close'}
          if (!ms) return {kind:'idle'}
          return new Promise(resolve=>{
            const timer=setTimeout(()=>{waiting=undefined;resolve({kind:'idle'})},ms)
            waiting=event=>{clearTimeout(timer);resolve(event)}
          })
        },
        close(){ socket.close() }
      })
    }
    return await use(Object.freeze({post,connect}))
  } finally {
    shutdown.abort()
    for (const socket of sockets) socket.terminate()
    await child.stop(true)
  }
}
