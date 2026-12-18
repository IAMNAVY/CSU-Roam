// SPDX-License-Identifier: GPL-3.0-only
import { readdir, readFile, lstat } from 'node:fs/promises'
import { fileURLToPath } from 'node:url'
import { join } from 'node:path'
import { createHash } from 'node:crypto'
import { setTimeout as sleep } from 'node:timers/promises'
import assert from 'node:assert/strict'

const root = fileURLToPath(new URL('../../docs/', import.meta.url))
const hash = data => createHash('sha256').update(data).digest('hex')
const files = new Map()

async function scan(dir = '') {
  for (const name of await readdir(join(root, dir))) {
    const key = dir + name
    const entry = await lstat(join(root, key))
    assert(!entry.isSymbolicLink(), 'Unexpected symlink: ' + key)
    if (entry.isDirectory()) {
      await scan(key + '/')
      continue
    }
    if (key === '.nojekyll') continue
    assert(entry.isFile() && entry.size > 0 && entry.size <= 25 * 1024 ** 2, 'Invalid file size: ' + key)
    assert(!/(^|\/)\.|(^|\/)_worker\.js$|\.(?:mp4|mov|blend\d*|pem|key|zip|log)$/i.test(key), 'Unexpected file: ' + key)
    const data = await readFile(join(root, key))
    if (/\.(?:[cm]?js|html|css|json)$/i.test(key)) {
      const code = data.toString('utf8')
      assert(!/xwechat_files|wxid_|cfut_|github_pat_|ghp_[A-Za-z0-9]{20}|[A-Z]:[\\/]Users[\\/]/i.test(code), 'Private data marker: ' + key)
      if (key.endsWith('.json')) JSON.parse(code)
    }
    files.set(key, hash(data))
  }
}

await scan()
for (const path of ['index.html','app.mjs','scene/map.json','scene/steps.json','scene/ground.bin',
  'scene/parts.bin','scene/tier0.bin','scene/tier1.bin','scene/tier2.bin']) {
  assert(files.has(path), 'Missing required site file: ' + path)
}
console.log('Local site checked:', files.size, 'files')

if (process.argv.includes('--live')) {
  const origin = 'https://ride.zonenan.pro/'
  const pending = new Set(files.keys())
  for (const delay of [0, 5000, 15000, 30000]) {
    await sleep(delay)
    const queue = Array.from(pending)
    async function worker() {
      while (queue.length) {
        const key = queue.pop()
        const path = key === 'index.html' ? '' : key.split('/').map(encodeURIComponent).join('/')
        try {
          const response = await fetch(origin + path, {signal: AbortSignal.timeout(30000)})
          if (response.ok && hash(Buffer.from(await response.arrayBuffer())) === files.get(key)) pending.delete(key)
        } catch (err) {
          console.warn(key, err.message)
        }
      }
    }
    await Promise.all(Array.from({length: 5}, worker))
    if (!pending.size) break
    console.warn('Waiting for production:', Array.from(pending).join(', '))
  }
  assert.equal(pending.size, 0, 'Production differs from docs/')
  console.log(origin, files.size, 'files verified by SHA-256')
}
