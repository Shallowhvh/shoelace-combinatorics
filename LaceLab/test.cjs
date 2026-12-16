const assert=require('node:assert/strict')
const source=require('node:fs').readFileSync('index.html','utf8').split('<script>')[1].split('</script>')[0]
const html=require('node:fs').readFileSync('index.html','utf8')
for(const tag of ['script','style']){
 const body=html.split('<'+tag+'>')[1].split('</'+tag+'>')[0]
 const hash=require('node:crypto').createHash('sha256').update(body).digest('base64')
 assert.ok(html.includes(tag+"-src 'sha256-"+hash+"'"),"Check the "+tag+" CSP hash")
}
new Function(source)
const {route,permutations,crossings}=new Function(source.split('// UI')[0]+'return {route,permutations,crossings}')()
for(let n=2;n<=6;n++){
 const P=permutations(Array.from({length:n-1},(_,i)=>i+1))
 const total=[1,4,36,576,14400][n-2],seen=new Set()
 for(let i=0;i<total;i++){
  const p=route(i,P)
  assert.equal(p[0],0)
  assert.equal(p.at(-1),0)
  for(let s=0;s<2;s++)assert.deepEqual(p.filter((_,j)=>j%2===s).sort(),[0,...P[0]])
  seen.add(p.join())
  // Count inversions after sorting segments by left endpoint, then right.
  const edges=p.slice(1).map((v,j)=>j%2?[v,p[j]]:[p[j],v]).sort(([a,b],[c,d])=>a-c||b-d)
  let count=0
  edges.forEach(([,b],j)=>{for(let k=0;k<j;k++)if(edges[k][1]>b)count++})
  assert.equal(crossings(p).length,count)
 }
 assert.equal(seen.size,total)
 console.log(n,total,'passed')
}
