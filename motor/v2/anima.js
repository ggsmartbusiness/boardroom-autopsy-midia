// Motor v2 · filma as cenas de cenas.html avançando o relógio quadro a quadro (Playwright/Chromium).
// uso: node anima.js trabalho.json   -> <out>/<quadro>.jpg por cena e <out>/caixas.json (textos no fim da cena, para o verificador)
const { chromium } = require('playwright'), fs = require('fs'), path = require('path')
;(async () => {
  const J = JSON.parse(fs.readFileSync(process.argv[2])), fila = [...J.cenas], b = await chromium.launch()
  const obreiro = async () => {
    const p = await b.newPage({ viewport: { width: J.W, height: J.H } })
    await p.goto('file://' + path.join(__dirname, 'cenas.html'))
    for (let c; (c = fila.shift());) {
      fs.mkdirSync(c.out, { recursive: true })
      await p.evaluate(x => monta(x), { ...c, W: J.W, H: J.H, safe: J.safe })
      for (const f of c.quadros) {
        await p.evaluate(t => { quadro(t) }, f / J.fps)
        await p.screenshot({ path: `${c.out}/${String(f).padStart(5, '0')}.jpg`, type: 'jpeg', quality: 93 })
      }
      await p.evaluate(t => { quadro(t) }, c.dur - .05)
      fs.writeFileSync(c.out + '/caixas.json', JSON.stringify(await p.evaluate(() => caixas())))
    }
  }
  await Promise.all(Array.from({ length: Math.min(3, fila.length) }, obreiro))
  await b.close()
})().catch(e => { console.error('ERRO na animação:', e.message); process.exit(1) })
