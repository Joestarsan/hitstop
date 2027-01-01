#!/usr/bin/env node
const { spawnSync } = require('node:child_process')
const { join } = require('node:path')
const win = process.platform === 'win32'
const r = spawnSync(win ? 'py' : 'python3',
  [...(win ? ['-3'] : []), '-E', join(__dirname, 'make_fight.py'), ...process.argv.slice(2)],
  { stdio: 'inherit' })
if (r.error) console.error('Install Python 3.9+ or use the browser editor.')
process.exitCode = r.status ?? 1
