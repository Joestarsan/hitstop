// Optional DOM integration check. Run with jsdom installed in a development environment.
const {JSDOM} = require('jsdom')
const fs = require('node:fs')
const assert = require('node:assert/strict')
const html = fs.readFileSync('docs/index.html','utf8')
for (const [name,query] of Object.entries({
  profile:'player=Joestarsan',
  skyline:'style=skyline&world=violet&player=Mika+Chen&line=I+MAKE+TINY+GAMES',
  terminal:'style=terminal&world=jade&player=atlas.dev&line=BUILDING+TOOLS+FOR+WRITERS',
  exams:'player=atlas&world=violet&boss=FINAL+EXAMS&a=OPEN+BOOK&b=ALL+NIGHT&c=LUCKY+GUESS'
})) {
  const w = new JSDOM(html, {runScripts:'dangerously',url:'https://example.org/#'+query,
    beforeParse(w) {
      w.URL.createObjectURL = ()=>'blob:example'
      w.URL.revokeObjectURL = ()=>{}
    }
  }).window
  const svg=w.eval('art')
  assert.ok(svg===fs.readFileSync('examples/'+name+'.svg','utf8'),name)
  const remix=w.eval('link')
  w.location.hash=new URL(remix).hash
  w.eval('load()')
  assert.ok(svg===w.eval('art'),name+' remix')
  w.document.querySelector('#player').value=''
  w.eval('update()')
  assert.equal(w.document.querySelector('#save').hasAttribute('href'),false)
  w.close()
  console.log(name+' + remix OK')
}
