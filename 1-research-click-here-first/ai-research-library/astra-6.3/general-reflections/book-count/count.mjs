// Counts newly filed Markdown text in the three collections. No network calls.
// From an existing checkout with both commits available, run node count.mjs.
// Two optional arguments substitute the beginning and ending Git revisions.
import { execFileSync } from "node:child_process"
const from = process.argv[2] || "4d29428cc4d88dcca84b27eda6c1bf9ebda5e7ae"
const to = process.argv[3] || "7afab064f94cdf37c097ca81a13c3af81a2c9275"
const git = (...args)=>execFileSync('git',args,{encoding:'utf8',maxBuffer:64*1024*1024})
const tree = ref=>git('ls-tree','--full-tree','-rz',ref).split('\0').filter(Boolean).map(s=>{
    const pos=s.indexOf('\t')
    return [s.slice(pos+1),s.slice(0,pos).split(' ')[2]]
})
const getText = sha=>git('cat-file','blob',sha)

function measure(before,after,getText) {
    const root = '1-research-click-here-first/ai-research-library/'
    const old = new Set(before.map(x=>x[0]))
    const blobs = new Set(before.map(x=>x[1]))
    const excluded = {duplicateContent:0, pointers:0, sampleFile:0}
    const groups = {}, lines = new Set(), entries = []
    const words = s=>s.match(/[\p{L}\p{N}]+(?:['’\-][\p{L}\p{N}]+)*/gu) || []
    const empty = ()=>({files:0, visible:0, prose:0, distinctLinesWords:0})
    const sum = empty()
    for (const [path,sha] of after) {
        if (old.has(path) || !path.startsWith(root)) continue
        const short = path.slice(root.length)
        if (!/^(?:Gemini Neon|astra-6\.3|opus-5\.5)\/(?:[^/]+\/)?[^/]+\.md$/i.test(short) || short.endsWith('/README.md')) continue
        if (blobs.has(sha)) {excluded.duplicateContent++; continue}
        blobs.add(sha)
        if (short.endsWith('/how-much-gold-sample-blocks.md')) {excluded.sampleFile++; continue}
        const src = getText(sha)
        if (src.includes('The complete essay is filed')) {excluded.pointers++; continue}
        const k=short.split('/')[0], target=groups[k]??=empty()
        const item=empty()
        item.files=1
        let code=false
        for (let line of src.split(/\r?\n/)) {
            if (/^\s*(?:~~~|\x60\x60\x60)/.test(line)) {code=!code; continue}
            if (code) continue
            const skip=/^\s*(?:>|#|\||[-+*]\s+\[|\d+\.\s+\[)/.test(line)
            const clean=line.replace(/<!--.*?-->/g,' ').replace(/<\/?[a-zA-Z][^>]*>/g,' ')
                .replace(/!?\[([^\]]*)\]\([^)]*\)/g,'$1').replace(/https?:\/\/\S+/g,' ')
            const tokens=words(clean)
            item.visible+=tokens.length
            if (skip || tokens.length<5) continue
            item.prose+=tokens.length
            const key=tokens.join(" ").toLowerCase()
            if (lines.has(key)) continue
            lines.add(key)
            item.distinctLinesWords+=tokens.length
        }
        for (const column of Object.keys(sum)) {
            target[column]+=item[column]
            sum[column]+=item[column]
        }
        entries.push({short,...item})
    }
    return {excluded,groups,sum,entries}
}

const report=measure(tree(from),tree(to),getText)
const picks=[
    "astra-6.3/literary-deep-dives/what-i-nearly-said.md",
    "astra-6.3/literary-deep-dives/how-long-have-you-known.md",
    "astra-6.3/literary-deep-dives/did-anybody-ask-for-me.md",
    "astra-6.3/literary-deep-dives/who-taught-you-to-do-that.md"
]
const readingRoute = report.entries.filter(e=>picks.includes(e.short))
const routeWords = readingRoute.reduce((total,item)=>total+item.distinctLinesWords,0)
console.log(JSON.stringify({from,to,routeWords,...report},null,2))
