'use strict';

// Observe only the sandbox process fields used by the isolated bridge.
// No application code or user profile is loaded.
if (process.type === 'renderer') {
  const {ipcRenderer} = require('electron');
  const properties = {};
  for (const name of ['argv', 'sandboxed', 'contextIsolated', 'platform']) {
    const {enumerable, writable, configurable} = Object.getOwnPropertyDescriptor(process, name);
    properties[name] = {enumerable, writable, configurable};
  }
  ipcRenderer.send('test-sandbox', {
    platform: process.platform, argv: process.argv.filter(arg => arg.startsWith('--test-scope=')),
    isolated: process.contextIsolated, sandboxed: process.sandboxed, properties,
  });
} else {
  const {app, BrowserWindow, ipcMain} = require('electron');
  const assert = require('node:assert/strict');
  const path = require('node:path');
  const fs = require('node:fs');
  const home = fs.mkdtempSync(path.join(require('node:os').tmpdir(), 'sandbox-process-'));
  app.setPath('userData', home);
  app.disableHardwareAcceleration();
  app.once('quit', () => fs.rmSync(home, {recursive:true, force:true}));
  const timer = setTimeout(() => app.exit(2), 15000);
  app.whenReady().then(async () => {
    const window = new BrowserWindow({show:false, webPreferences:{
      sandbox:true, webSecurity:true, contextIsolation:true, nodeIntegration:false,
      preload:__filename, additionalArguments:['--test-scope=preload'],
    }});
    window.webContents.session.webRequest.onBeforeRequest((request, complete) => {
      complete({cancel:!request.url.startsWith('data:text/html,')});
    });
    const ready = new Promise(resolve => ipcMain.once('test-sandbox', (event, state) => {
      assert.equal(event.sender, window.webContents);
      resolve(state);
    }));
    await window.loadURL('data:text/html,<title>Sandbox</title>');
    const result = await ready;
    assert.equal(result.platform, process.platform);
    assert.deepEqual(result.argv, ['--test-scope=preload']);
    assert.equal(result.isolated && result.sandboxed, true);
    assert.equal(await window.webContents.executeJavaScript('typeof process'), 'undefined');
    console.log(JSON.stringify({electron:process.versions.electron, ...result}));
    clearTimeout(timer);
    window.destroy();
    app.quit();
  }).catch(error => { console.error(error); app.exit(1); });
}
