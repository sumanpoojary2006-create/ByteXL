const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const html=fs.readFileSync(process.env.UPLOADER_HTML||__dirname+'/../index.html','utf8');
const source=html.slice(html.indexOf('  async function convertSelectedZip('),html.indexOf('  async function convertInBrowser('));
(async()=>{
  const elements=new Map(),errors=[];let conversions=0,publications=0;
  const $=id=>{if(!elements.has(id))elements.set(id,{value:'',checked:false,disabled:false,style:{},classList:{contains:()=>false}});return elements.get(id);};
  $('readingSelect').value='course-1';$('uploadChoice').checked=true;
  const context={$ ,document:{querySelectorAll:()=>[]},JSON,setProgress(){},setStep(){},updateControls(){},
    showError:m=>errors.push(m),setupContentPreview(){},
    resetPreparedUpload:()=>vm.runInContext('retryConversion=null;retryConversionKey="";',context),
    async convertInBrowser(){conversions++;return {zipBlob:{},outputName:'ready.zip',uploadFiles:[{path:'Topic.md',markdown:'Converted'}]};},
    async previewProductUpload(){publications++;if(publications===1)throw Error('Failed to fetch');}};
  vm.createContext(context);vm.runInContext('let processing=false,zipBlob={},retryConversion=null,retryConversionKey="",preparedZipBlob,preparedZipName;'+source,context);
  await context.convertSelectedZip();assert.equal(conversions,1);assert.equal(errors.length,1);
  await context.convertSelectedZip();assert.equal(conversions,1);assert.equal(publications,2);
  $('readingSelect').value='course-2';await context.convertSelectedZip();assert.equal(conversions,2);
  $('imageChoice').checked=true;await context.convertSelectedZip();assert.equal(conversions,3);
  console.log('Retry reuses converted files; course and conversion setting changes invalidate cached results.');
})().catch(error=>{console.error(error);process.exitCode=1;});
