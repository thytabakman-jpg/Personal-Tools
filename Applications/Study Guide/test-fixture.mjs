import {readFileSync} from 'node:fs';
import vm from 'node:vm';
import {fileURLToPath} from 'node:url';
import path from 'node:path';
const root=path.dirname(fileURLToPath(import.meta.url));
const manifest=JSON.parse(readFileSync(path.join(root,'modules.json'),'utf8'));
// The small fixture covers the original assessment/navigation subset; the integrated fixture covers bootstrap, repository, archive and learning modules.
const fixtureModules=new Set(['02','03','05','06','07','14','15','16','22','23','24','25','26','28','29','30','32','33','34']);
const context=vm.createContext({console,window:{}});
const read=p=>readFileSync(path.join(root,p),'utf8');
vm.runInContext(read('fixture.js'),context);
for(const module of manifest){
  const id=module.match(/\/(\d\d)-modules-/)?.[1];
  if(id&&fixtureModules.has(id))vm.runInContext(read(module),context,{filename:module});
}
console.log(vm.runInContext('fixtureVerify()',context));
