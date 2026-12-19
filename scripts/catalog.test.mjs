import test from 'node:test';import assert from 'node:assert/strict';import {mkdtempSync,rmSync,readFileSync} from 'node:fs';import {tmpdir} from 'node:os';import {join} from 'node:path';import {buildCatalog} from './catalog/build.js';
test('large catalogs bound root and leaf sizes',()=>{const directory=mkdtempSync(join(tmpdir(),'catalog-'));try{const objects=Array.from({length:10001},(_,i)=>({id:'partner.test.object'+i,name:'能力'+i,type:'partner',versions:[{version:'0.1.1'}]}));const root=buildCatalog({directory,kind:'abilities',source:{id:'test',name:'test'},objects});assert.equal(root.count,10001);assert.ok(readFileSync(join(directory,'index.json')).length<8192);const check=ref=>{const n=JSON.parse(readFileSync(join(directory,ref.url)));if(n.entries)assert.ok(n.entries.length<=40);else n.children.forEach(c=>check(c.ref));};check(root.directory);}finally{rmSync(directory,{recursive:true,force:true});}});

import {mkdirSync,writeFileSync,existsSync} from 'node:fs';import {gzipSync} from 'node:zlib';import {buildAbilitySource} from './build.mjs';import {digest} from './catalog/protocol.js';
test('partner-only distribution keeps frozen member archives and historical shards while listing the whole bundle',()=>{
 const root=mkdtempSync(join(tmpdir(),'ability-products-'));try{
  const a='partner.author.coach',m='competency.author.method';writeFileSync(join(root,'ksf-source.yaml'),`kind: ksf-ability-source\nschema_version: 2\nid: source\nname: Source\ndistribution:\n  entries: [${a}]\n`);
  const save=(id,version,distribution,others=[])=>{const object={id,type:id.split('.')[0],name:id,version,...(distribution?{distribution}: {})};const bytes=gzipSync(Buffer.from(JSON.stringify({protocol:'ksf-ability-package-v1',sourceId:'source',roots:[id],objects:[object,...others],files:[]})));mkdirSync(join(root,'releases',id),{recursive:true});writeFileSync(join(root,'releases',id,version+'.ksfability'),bytes);return{object,bytes};};
  mkdirSync(join(root,'releases'),{recursive:true});
  writeFileSync(join(root,'releases','.DS_Store'),'Finder metadata');
  const oldA=save(a,'0.1.0'),oldM=save(m,'0.1.0');const legacy=buildCatalog({directory:join(root,'legacy'),kind:'abilities',source:{id:'source',name:'Source'},objects:[oldA,oldM].map(({object,bytes})=>({...object,versions:[{...object,package:{url:'packages/'+digest(bytes)+'.ksfability',size:bytes.length,sha256:digest(bytes)}}]}))});
  save(a,'0.2.0',{entry:true,owners:[a],members:[{id:m,name:m,version:'0.1.0',type:'competency'}]},[oldM.object]);const result=buildAbilitySource({root});assert.equal(result.count,1);assert.equal(result.archives,3);
  const index=JSON.parse(readFileSync(join(root,'dist/index.json'))),leaf=JSON.parse(readFileSync(join(root,'dist',index.directory.url)));assert.deepEqual(leaf.entries.filter(o=>!o.withdrawn).map(o=>o.id),[a]);assert.equal(leaf.entries.find(o=>o.id===a).distribution.members[0].id,m);assert.equal(leaf.entries.find(o=>o.id===m).bundled,true);assert.ok(existsSync(join(root,'dist',legacy.directory.url)));assert.ok(existsSync(join(root,'dist/packages',digest(oldM.bytes)+'.ksfability')));assert.ok(readFileSync(join(root,'releases',m,'0.1.0.ksfability')).equals(oldM.bytes));
 }finally{rmSync(root,{recursive:true,force:true});}
});

import {checkAbilityReferences} from './ability-reference-check.mjs';
import {verifyPublisher} from './publisher-policy.mjs';
test('assistant publication accepts its author and reserves the exact diagram transfer',()=>{
 assert.equal(verifyPublisher(['assistant.yinbaiyuan.example','competency.ksf.diagram-expression'],'yinbaiyuan').verified,true);
 assert.throws(()=>verifyPublisher(['assistant.yinbaiyuan.example'],'someone-else'),{code:'PUBLISHER_NAMESPACE'});
 assert.throws(()=>verifyPublisher(['competency.ksf.diagram-expression'],'someone-else'),{code:'PUBLISHER_NAMESPACE'});
 assert.throws(()=>verifyPublisher(['competency.ksf.system-release'],'yinbaiyuan'),{code:'PUBLISHER_NAMESPACE'});
});
test('assistant exact references are checked against the installed product',()=>{
 const a='assistant.author.delivery',p='partner.author.product',make=version=>({protocol:'ksf-ability-package-v1',objects:[{id:a,relative:'a'},{id:p,relative:'p',version:'0.2.0'}],files:[{path:'a/assistant.md',content:Buffer.from(p+'@'+version).toString('base64')},{path:'p/partner.md',content:Buffer.from('# Product').toString('base64')}]});
 assert.throws(()=>checkAbilityReferences(make('0.1.0')),/Stale ability reference/);assert.equal(checkAbilityReferences(make('0.2.0')),2);
});
test('current executable references must match bundled method versions',()=>{
 const a='partner.author.coach',m='competency.author.method';const make=version=>({protocol:'ksf-ability-package-v1',objects:[{id:a,relative:'a'},{id:m,relative:'m',version:'0.1.3'}],files:[{path:'a/partner.md',content:Buffer.from('Read `'+m+'@'+version+'` before work.').toString('base64')},{path:'m/competency.md',content:Buffer.from('# Method').toString('base64')}]});assert.throws(()=>checkAbilityReferences(make('0.1.1')),/Stale ability reference/);assert.equal(checkAbilityReferences(make('0.1.3')),2);
});

import YAML from 'yaml';
import {gunzipSync} from 'node:zlib';
test('four partner entries share the diagram method and depend on Core for comparison', () => {
  const {distribution:{entries}} = YAML.parse(readFileSync('ksf-source.yaml','utf8'));
  const versions = {'time-manager':'0.2.0','senior-interaction-designer':'0.2.2','system-architect':'0.2.1','product-partner':'0.3.0'};
  assert.deepEqual([...entries].sort(), Object.keys(versions).map(name=>'partner.yinbaiyuan.'+name).sort());
  for(const id of entries){
    const name = id.split('.').at(-1);
    const packet = JSON.parse(gunzipSync(readFileSync(join('releases',id,versions[name]+'.ksfability'))));
    assert.deepEqual(packet.roots,[id]);
    const diagram = packet.objects.find(o=>o.id==='competency.ksf.diagram-expression');
    if(name!=='time-manager') assert.equal(diagram.distribution.entry,false);
    assert.ok(packet.objects.every(o=>!o.id.startsWith('assistant.') && !o.id.endsWith('-extraction')));
    if(name==='senior-interaction-designer') {
      const references = packet.files.filter(f=>/\/(partner|competency)\.md$/.test(f.path))
        .map(f=>Buffer.from(f.content,'base64').toString().split('---')[1])
        .filter(s=>s?.includes('competency.ksf.comparison-extraction@0.1.1'));
      assert.equal(references.length,2);
    }
  }
});
