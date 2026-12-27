// The two drawings of the README, held against the front page and against what the build reads. The shared check looks at the rest.
import assert from 'node:assert/strict'
import { globSync, readFileSync } from 'node:fs'
import { test } from 'node:test'

const root = new URL('..', import.meta.url).pathname, read = (file: string) => readFileSync(root + file, 'utf8')

test('the doors of the front page stand in the drawing, each with its question', () => {
  const plain = (text: string) => text.toLowerCase().replace(/[^a-z]+/g, ' ').trim()
  const boxes = [...read('docs/drawings/doors.drawio').matchAll(/ (?:value|label)="([^"]*)"/g)].map(([, text]) => plain(text!.replace(/&lt;.*?&gt;/g, ' ')))
  const doors = [...read('docs/index.md').matchAll(/^- \*\*\[(.+?)\]\([a-z-]+\/index\.md\)\*\*\n\n {4}(.+)$/gm)]
  assert.equal(doors.length, 4)
  for (const [, name, question] of doors) {
    assert.ok(boxes.some(words => `${words} `.startsWith(`${plain(name!)} `)), `docs/drawings/doors.drawio has no door called ${name}`)
    assert.ok(boxes.includes(plain(question!)), `docs/drawings/doors.drawio does not ask: ${question}`)
  }
})

test('the drawing names every repository that the build reads', () => {
  const words = [...read('docs/drawings/pages.drawio').matchAll(/ (?:value|label)="([^"]*)"/g)].flatMap(([, text]) => text!.replace(/&lt;.*?&gt;/g, ' ').split(/\s+/))
  const code = globSync('site/*.ts', { cwd: root }).map(read).join('\n')
  // company-specs comes as a package, @pavedroads/company-specs, so no call in the code names it.
  const reads = new Set(['company-specs', ...[...code.matchAll(/(?:onMain|folderOf)\('([a-z-]+)'\)/g)].map(([, name]) => name!)])
  assert.ok(reads.size > 4, 'the build reads other repositories in another way now, so this test sees too few')
  // platform-workflows gives no page, only the program that looks for private things.
  assert.deepEqual([...reads].filter(name => name !== 'platform-workflows' && !words.includes(name)), [])
})
