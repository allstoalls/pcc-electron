/** The parent owns one child and its authentication. A document can request
 * relative resource paths only. The child is stopped before the owner dies. */
export async function withDesktopSession(child, allow, use) {
  const shutdown = new AbortController()
  try {
    const ready = await child.start()
    const {authenticationCookie} = ready
    const url = new URL(ready.url)
    if (url.protocol !== 'http:' || url.hostname !== '127.0.0.1' || !url.port ||
        url.username || url.password || url.pathname !== '/' || url.search || url.hash ||
        !authenticationCookie || /[\r\n]/.test(authenticationCookie)) {
      throw Error('Invalid desktop startup response')
    }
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
    return await use(Object.freeze({post}))
  } finally {
    shutdown.abort()
    await child.stop(true)
  }
}
